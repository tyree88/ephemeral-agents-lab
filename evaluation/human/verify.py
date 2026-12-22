"""Run the distributed kit in clean directories with no network or activated environment."""
import json
from pathlib import Path
from subprocess import run
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

out = Path(sys.argv[1]).resolve()
with TemporaryDirectory() as temp:
    root = Path(temp)
    def call(action, answers="", expected=0):
        result = run([sys.executable, "-B", "trial.py", *action.split()], cwd=root, input=answers,
                     capture_output=True, text=True, timeout=90)
        assert result.returncode == expected, (result.stdout, result.stderr)
        return result.stdout + result.stderr

    with ZipFile(out / "EA-developer.zip") as kit:
        assert len(kit.namelist()) == 7 and "reference.py" not in kit.namelist()
        kit.extractall(root)
    call("start")
    call("stuck", "1\n")
    call("resume")
    call("install")
    assert "Starter detected" in call("check")
    with ZipFile(out / "EA-facilitator.zip") as facilitator:
        reference = facilitator.read("reference.py").decode()
    # A common mistake: issue a new grant on every approval retry.
    (root / "app.py").write_text(reference.replace("request_key=job_key", "request_key=__import__('secrets').token_hex(8)"))
    call("ready approval")
    assert "same handle" in call("check", expected=1)
    # Another: treat every signed-in person as the courier.
    (root / "app.py").write_text(reference.replace("lambda: self.sessions.get(channel)", "lambda: 'courier' if channel in self.sessions else None")
                                 .replace("fetch(self.sessions.get(channel)", "fetch('courier'"))
    assert "Reject unknown callers" in call("check", expected=1)
    (root / "app.py").write_text(reference)
    assert "All checks passed" in call("check")
    call("finish", "1\n")
    call("finish", "1\n"*7)
    report = json.loads((root / "response.json").read_text())
    assert report["version"] == 2
    assert [e["detail"] for e in report["events"] if e["event"] == "ready"] == ["approval"]
    assert sum(e["event"] == "baseline" for e in report["events"]) == 1
    assert sum(e["event"] == "attempt" for e in report["events"]) == 3
    assert len(report["answers"]) == 8 and "start" not in report
    assert [e["detail"] for e in report["events"] if e["event"] == "failed"] == ["approval", "scope"]
    assert sum(e["event"] == "passed" for e in report["events"]) == 8
    assert "Timer stopped" in call("check", expected=1)
    print("PASS  Offline install, unscored starter, broken retry, shared identity, reference, resume survey, report")
    root = root / "early"
    with ZipFile(out / "EA-developer.zip") as kit:
        kit.extractall(root)
    call("start")
    call("stuck", "1\n")
    call("finish", "1\n"*8)
    report = json.loads((root / "response.json").read_text())
    assert report["events"][-2]["detail"] == "stopped while stuck" and report["events"][-1]["event"] == "stopped"
    print("PASS  Early exit without installation")
