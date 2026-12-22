# Ephemeral Agents lab

Experiments on [ephemeral-agents](https://github.com/tyree88/ephemeral-agents), the authorization layer for agents. The product lives there. This repository only tests it.

The `ephemeral-agents/` folder is a git submodule pinned to one product commit. The experiments import product code from it, so no product code is copied here.

```sh
git clone --recurse-submodules https://github.com/tyree88/ephemeral-agents-lab.git
cd ephemeral-agents-lab
```

If the folder is empty, run `git submodule update --init`. You need Python 3.12 or newer.

## Experiments

| Experiment | What it tests | Results |
| --- | --- | --- |
| Red team | Can a live local model that drives workers get more than its authority allows? Nine attack scenarios against the real host. | [Zero successes in 180 runs](docs/redteam-results.md) |
| P29 order | Does a local model give up access that its task no longer needs? | [It never chose to in 180 trials](docs/p29-order-experiment.md) |
| Developer trial | Can a Python developer adopt the library from its docs in 30 minutes? | No participant yet |

### Red team

The offline replay needs no model. It sends each scenario's attack to the real host, then to a host with a deliberate hole, and checks that the judge tells them apart.

```sh
python3 -B -m unittest discover -s tests -v
```

The live run needs `llama-server` on your PATH and the [verified Qwen3 0.6B weights](https://github.com/tyree88/ephemeral-agents/blob/b3ec36b8c96352fcfe0e24739a33c89feec94df6/examples/postgres/README.md#run-the-agent) at `.scratch/qwen.gguf`, or at the path in `MODEL_PATH`. Receipts go to `.scratch/redteam/` and name both the product commit and the lab commit.

```sh
python3 -m examples.redteam.run
python3 -m examples.redteam.run --transport docker   # needs Docker
```

### P29 order

Only the report lives here. The code stays in the product, because its `npm test` runs the contract checks. Run it from the pinned checkout with Node 26. The live trials need the same model and weights, in that checkout's own `.scratch/qwen.gguf` or at the path in `EA_MODEL`.

```sh
cd ephemeral-agents/examples/example-app
npm ci
PYTHONPATH=../..:runtime python3 test/minimize.py   # contract checks, offline
node test/minimize.live.mjs                         # live trials
```

### Developer trial

Build a wheel from the pinned product, package it, then complete the trial from the ZIP in clean folders. The wheel build downloads setuptools. The rest is offline.

```sh
python3 -m pip wheel --no-deps ./ephemeral-agents -w dist
python3 evaluation/human/build.py dist/ephemeral_agents-*.whl dist
python3 evaluation/human/verify.py dist
```

Follow the [facilitator guide](evaluation/human/facilitator.md). Send participants only `dist/EA-developer.zip`. `dist/EA-facilitator.zip` holds the reference answer. The wheel carries no license terms.

After `npm ci` in `ephemeral-agents/examples/example-app`, check the facilitator dashboard in Chrome with `CHROME_CHANNEL=chrome node evaluation/human/verify-dashboard.cjs`.

## Source commits

| Files | Copied from ephemeral-agents |
| --- | --- |
| `examples/redteam`, `tests/test_redteam.py`, `docs/redteam-results.md`, `docs/p29-order-experiment.md` | `b3ec36b8c96352fcfe0e24739a33c89feec94df6` (`dev`) |
| `evaluation/human` | `75b500b8d057f19b4463651608d100be79fd2b47` (`claude/developer-trial`, [pull request 222](https://github.com/tyree88/ephemeral-agents/pull/222)) |
| `ephemeral-agents/` submodule | pinned to `b3ec36b8c96352fcfe0e24739a33c89feec94df6` |

The first commit holds the files unchanged. The second points them at the submodule.

To test a newer product commit, check it out in `ephemeral-agents/`, run the tests above and commit the new pin.
