# Security policy

LedgerGuard uses only synthetic data for a fictional company. Still, API keys, CI secrets
and the held-out answers have to stay private.

## Reporting a problem

**Don't open a public issue, pull request or Discord message for a security problem.**

Report it privately instead:

- Use GitHub's **Security → Report a vulnerability** on this repository, or
- email shubham.pandey@theoneleap.com

Please include what you found, where it is (file, commit or link), and how to reproduce it.
A maintainer will reply within 48 hours.

## What to report

- An API key, token or `.env` file committed anywhere in the repo or its history
- A workflow that could expose CI secrets, especially to pull requests from forks
- Any leak of the held-out test answers
- Agent code that gets around the data access rules: business-unit and clearance checks,
  read-only tables, or reading `evals/`
- Vulnerable dependencies with a known exploit

## If you leaked a key yourself

1. **Revoke or rotate the key straight away** with your provider. Deleting the commit isn't
   enough, because the key stays in git history and forks.
2. Report it as described above so a maintainer can clean up the history if needed.
3. Check your provider's usage page for calls you didn't make.

## Rules that keep the project safe

- Never commit `.env` files, API keys, `data/out/`, generated data or notebooks with outputs.
- Use your own API key with a spending limit. Never add paid API calls to CI.
- Pull request workflows must not use secrets or the `pull_request_target` trigger. CI checks this.
- Only maintainers hold the evals key (`LLM_API_KEY` secret), which has a hard monthly cap.

## Supported versions

Only the `main` branch is supported.
