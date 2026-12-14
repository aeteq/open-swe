**Upstream as-is.**

- **What:** `SteeringMiddleware` (`packages/pypi/src/managed_deepagents/_steering.py`) also takes a queued run whose webhook is the live run's own webhook, read once per run with `runs.get`. Runs with any other webhook still run on their own.
- **Why:** Open SWE's backend puts its run-complete webhook on every run, steered follow-ups included (`openswe/threads/runtimes.py`), so the vendored middleware, which refuses any run with a webhook, never took a dashboard follow-up into the live run (`tests/e2e/tests/inbox.spec.ts`). The live run's webhook reports the taken message's work when it ends, so nothing is lost.
- **Upstream:** MDA's steering needs to take a run whose webhook matches the live run's (Open SWE's upstream code assumes it does). Drop this once the vendored tree has that.
