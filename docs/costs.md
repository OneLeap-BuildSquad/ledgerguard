# Costs

LedgerGuard calls paid LLM APIs. This page explains who pays for what and how to keep
costs under control.

## Who pays

| Where | Key | Who pays | Limit |
| --- | --- | --- | --- |
| Your own build, in your fork | Your own key in `.env` | You | Set your own limit (see below) |
| Pull request CI | None | Nobody | No paid calls allowed |
| Evals on `main` | `LLM_API_KEY` repository secret | The project | Hard cap of 50 USD a month |

## Your own key

1. Create a key with your LLM provider.
2. **Set a monthly spending limit before your first call.** We suggest
   10 USD a month to start.
3. Put the key in your `.env` file only (see `.env.example`).
4. If the key leaks, revoke it straight away and follow [SECURITY.md](../SECURITY.md).

## Keeping runs cheap

- Develop on a few invoices first, not all 300.
- Cache model responses locally while you iterate, and don't commit the cache.
- Use OCR or text extraction for scanned PDFs once, then reuse the result.
- Use a smaller model for simple steps and keep the larger one for hard decisions.
- Work out your cost per invoice (run cost divided by invoices) and post it with your weekly score.
- Score with `python evals/run_evals.py --predictions my_run.csv`. Scoring itself is free.

## CI rules

- Pull request CI (`ci.yml`) needs no keys and must never make paid API calls.
- Pull request workflows must not use secrets or the `pull_request_target` trigger. CI checks this.
- The evals workflow (`evals.yml`) runs only on pushes to `main` or when a maintainer starts it by hand.

## Project budget

Maintainers review the evals spend each month. If the cap is reached, evals stop until
the next month. Post questions about costs on Discord.
