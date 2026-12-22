# Ephemeral Agents · Developer trial

You have 30 minutes to try a local Python library in a small delivery app. Stopping early is useful feedback. You can finish at any point.

**Before opening the guide**, extract this folder and open a terminal here. Use Python 3.12 or newer with venv and pip. On Windows replace `python3` with `py -3.12` or a newer version. No API keys, account or internet access are needed.

## 1. Start the clock

The runner saves elapsed seconds, named steps, check outcomes, optional blocker categories and your survey choices in this folder. When you check, it compares app.py with the starter locally and records the last save time relative to the start. No file contents or fingerprints go into the report. It does not collect source, terminal output, keystrokes, machine IDs or names. Nothing is sent automatically. To participate, run the commands below. If you prefer to stop, delete the extracted folder.

```sh
python3 trial.py start
python3 trial.py install
```

The second command creates a private virtual environment, installs the supplied wheel offline and checks the import. No activation needed. If Python itself fails to start, tell the facilitator which step failed. Please use only these files and your usual editor. Leave AI assistance off during the timed attempt. If you use outside help, tell us at the end.

## 2. Protect a delivery lookup

Two jobs run for the same signed-in courier and the same parcel. A dispatcher cancels one job while its lookup is in progress. The other job must finish. Use the installed Ephemeral Agents library to control access.

Start at the top of [the Python guide](GUIDE.md) with **Which guard should I use?** The library is already installed, so skip **Installation** and continue to **Complete example**. To try the API, save that example as `example.py` and run `.venv/bin/python example.py` (Windows PowerShell uses `.venv\Scripts\python.exe example.py`). It should print `Access denied` after a successful first read and cancellation. This optional scratch file is never collected.

For the exercise, edit **app.py only**. Keep the existing delivery service and public method signatures. Use synthetic data only.

- Let the assigned courier see only the public status. Preserve the service's own access checks.
- Give each job independent permission for 60 seconds. Repeating the same job key must reuse its approval.
- After cancellation, withhold any undelivered result. A retry must make zero new storage calls.
- Deny unknown callers, a changed session or a different parcel. Return `None` on denial.
- Keep a decision trace available to the host through `host.authority.read_trace()`.

Before editing, run `python3 trial.py check` once. The unchanged starter is a baseline and will not count as a failed attempt.

**As you work**, mark a step when you think you have implemented it, before testing. For example, run `python3 trial.py ready approval` when approval is ready. The step names are `approval`, `read`, `scope`, `cancel`, `retry` and `session`. If you did several together, list them in one command, such as `python3 trial.py ready read scope`. Skip any marker you missed. No need to estimate.

Run the checks as often as you like. They use the private environment.

```sh
python3 trial.py check
```

**If stuck**, run `python3 trial.py stuck` once and choose a category. Keep trying. Run `python3 trial.py resume` when you get past it. This records time spent stuck. It does not pause the timer. A successful final check or finish closes an open marker.

## 3. Finish even if blocked

At 30 minutes, when all checks pass, or whenever you would normally give up, run the following command. It stops the clock before asking a few questions.

```sh
python3 trial.py finish
```

Review **response.json** and share just that file with whoever invited you if you wish. Please include a sentence about what you expected at the hardest step, without confidential details. No need to return code or logs. If setup failed, finish works with the original Python interpreter. A fresh extraction starts a new trial.
