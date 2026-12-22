"""Local, opt-in usability log. No external services or free-text data."""
import asyncio
from hashlib import sha256
import json
import os
from pathlib import Path
import secrets
import subprocess
import sys
import time
import venv

os.chdir(Path(__file__).resolve().parent)
STATE = Path(".trial.json")
PY = Path(".venv/Scripts/python.exe" if os.name == "nt" else ".venv/bin/python").absolute()  # Resolving the link would leave the environment.
STEPS = ["approval", "read", "scope", "cancel", "retry", "session"]
QUESTIONS = [
    ("help", "What help did you use?", ["kit only", "human", "AI", "other docs", "multiple"]),
    ("friction", "Where did you spend the most effort?", ["setup", "docs", "approval", "binding",
     "scope", "cancellation", "diagnostics", "test harness", "none"]),
    ("ease", "How easy was the task overall? 1 = very difficult, 7 = very easy", list("1234567")),
    ("past", "When did you last face a comparable access problem?", ["last 30 days", "last 90 days",
     "longer ago", "never", "unsure"]),
    ("current", "What do you use today?", ["in-house checks", "another product", "manual review",
     "no control", "no similar workflow", "other"]),
    ("choice", "For your next comparable task, which would you choose?", ["keep current approach",
     "build it myself", "use another tool", "try this library", "no comparable task", "unsure"]),
    ("barrier", "What would most limit adoption?", ["no need", "maintenance", "trust or review",
     "runtime or deployment", "integration effort", "cost", "none", "other"]),
    ("next", "What would you realistically do next? No commitment required.", ["nothing",
     "read more", "share with a colleague", "test on my own project", "discuss a pilot"]),
]


def choose(title, choices):
    choices = choices + ["skip"]
    print(title)
    print("  ".join(f"{i+1}. {label}" for i, label in enumerate(choices)))
    while True:
        answer = input("> ").strip()
        if answer in map(str, range(1, len(choices)+1)):
            return choices[int(answer)-1]


def save():
    tmp = STATE.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, indent=2), encoding="utf8")
    tmp.replace(STATE)


def event(label, detail=""):
    elapsed = max(round(time.time()-state["start"]), state["events"][-1]["s"] if state["events"] else 0)
    state["events"].append({"s": elapsed, "event": label, "detail": detail})
    save()
    print(f"[{elapsed}s] {label} {detail}", flush=True)


def close_marker(reason):
    if state.pop("stuck", None):
        event("resolved", reason)


def check():
    from checks import exercise
    current = None
    def stage(name):
        nonlocal current
        if current:
            event("passed", current)
        current = name
    app = Path("app.py")
    if app.is_file():
        # Compare locally, including when the starter is restored. Never export code or hashes.
        if sha256(app.read_bytes().replace(b"\r\n", b"\n")).hexdigest() == "__STARTER_DIGEST__":
            event("baseline", "unchanged starter")
            print("Starter detected. No implementation scored. Edit app.py and run check again.")
            return
        modified = app.stat().st_mtime
        if state["start"] <= modified <= time.time():
            event("save observed", str(round(modified-state["start"])))
    event("attempt")
    stage(STEPS[0])
    try:
        asyncio.run(asyncio.wait_for(exercise(stage), timeout=12))
    except Exception as exc:
        event("failed", current)
        print(type(exc).__name__, str(exc) or "Complete the current step in app.py.")
        if not isinstance(exc, (AssertionError, NotImplementedError)):
            import traceback
            traceback.print_exc()
        raise SystemExit(1)
    event("passed", current)
    close_marker("check passed")
    event("success")
    print("All checks passed. Run trial.py finish.")


def main(command):
    global state
    if command == "start" and not STATE.exists():
        state = dict(version=2, trial=secrets.token_hex(5), start=time.time(), events=[], answers={})
        event("started")
        return
    if not STATE.exists():
        raise SystemExit("Run trial.py start first.")
    state = json.loads(STATE.read_text(encoding="utf8"))
    if command == "start":
        raise SystemExit("Trial already started. Use a new extraction to restart.")
    if any(e["event"] == "stopped" for e in state["events"]) and command != "finish":
        raise SystemExit("Timer stopped. Run trial.py finish to complete the survey.")
    if command == "install":
        event("install attempt")
        try:
            wheel, = Path(".").glob("ephemeral_agents-*.whl")
            venv.create(".venv", with_pip=True, symlinks=os.name != "nt")  # Some standalone builds break when copied.
            subprocess.run([str(PY), "-I", "-m", "pip", "--isolated", "install", "--no-index",
                            "--disable-pip-version-check", "--no-deps", str(wheel)], check=True)
            subprocess.run([str(PY), "-I", "-c", "from authorization import Authority"], check=True)
        except Exception as exc:
            event("install failed")
            raise SystemExit(f"{exc}\nCheck Python venv and pip support, then retry or finish.")
        event("installed")
    elif command == "ready":
        names = sys.argv[2:]
        if not names or any(k not in STEPS for k in names):
            raise SystemExit("Use ready followed by one or more of: " + " ".join(STEPS))
        for name in dict.fromkeys(names):
            event("ready", name)
    elif command == "check":
        if not PY.exists():
            event("missing environment")
            raise SystemExit("Run trial.py install first.")
        raise SystemExit(subprocess.call([str(PY), "-E", "-s", "-B", "trial.py", "_check"]))
    elif command == "_check":
        check()
    elif command == "stuck":
        if state.get("stuck"):
            raise SystemExit("A marker is already open. Use resume once unstuck.")
        state["stuck"] = choose("What is blocking you?", QUESTIONS[1][2][:-1])
        event("stuck", state["stuck"])
    elif command == "resume":
        close_marker("self-reported")
    elif command == "finish":
        if not any(e["event"] == "stopped" for e in state["events"]):
            close_marker("stopped while stuck")
            event("stopped")
        for key, title, choices in QUESTIONS:
            if key not in state["answers"]:
                try:
                    state["answers"][key] = choose(title, choices)
                except (EOFError, KeyboardInterrupt):
                    print("Partial response saved. Run finish again to resume.")
                    break
                save()
        report = {k: state[k] for k in ("version", "trial", "events", "answers")}
        Path("response.json").write_text(json.dumps(report, indent=2), encoding="utf8")
        print("Review response.json before sharing it. Thank you.")
    else:
        raise SystemExit("Use start, install, ready, check, stuck, resume or finish.")


if __name__ == "__main__":
    if sys.version_info < (3, 12):
        raise SystemExit("Please use Python 3.12 or newer.")
    main(sys.argv[1] if len(sys.argv) >= 2 else "")
