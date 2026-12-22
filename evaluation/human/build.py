"""Build separate, allowlisted ZIPs from a matching local wheel."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

here = Path(__file__).resolve().parent
root = here.parents[1] / "ephemeral-agents"  # The pinned product checkout.
parser = ArgumentParser()
parser.add_argument("wheel", type=Path)
parser.add_argument("out", type=Path)
args = parser.parse_args()
args.out.mkdir(parents=True, exist_ok=True)
with ZipFile(args.wheel) as wheel:
    if (wheel.read("authorization.py") != (root / "authorization.py").read_bytes()
            or any(name != "authorization.py" and ".dist-info/" not in name for name in wheel.namelist())):
        raise SystemExit("Build a fresh core wheel from the pinned ephemeral-agents checkout.")
with ZipFile(args.out / "EA-developer.zip", "w", ZIP_DEFLATED) as package:
    for name in ("app.py", "checks.py", "delivery.py", "README.md"):
        package.write(here / "developer" / name, name)
    starter = (here / "developer/app.py").read_text(encoding="utf8")
    digest = sha256(starter.encode()).hexdigest()
    runner = (here / "developer/trial.py").read_text(encoding="utf8")
    package.writestr("trial.py", runner.replace("__STARTER_DIGEST__", digest))
    package.write(args.wheel, args.wheel.name)
    package.write(root / "docs/python.md", "GUIDE.md")
with ZipFile(args.out / "EA-facilitator.zip", "w", ZIP_DEFLATED) as package:
    for name in ("dashboard.html", "facilitator.md", "follow-up.csv", "reference.py"):
        package.write(here / name, name)
