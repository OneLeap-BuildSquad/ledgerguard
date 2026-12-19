# ledgerguard
LedgerGuard – A multi-agent AI system for secure, controlled enterprise workflows.

Get the data: see data/README.md. There is no starter code.
## How to join

1. **Say hello.** Join our Discord: https://discord.gg/VgGEagER6C. Tell us your GitHub username and
   which squad you'd like to join: agents, retrieval, control, ingestion, tools or common.
2. **Get access.** A maintainer adds you to the OneLeap-BuildSquad GitHub organisation and
   your squad's team. Until then you can fork the repo and open pull requests from your fork.
3. **Set up your machine.**
   - Python 3.11, plus `ruff` and `pytest`.
   - Clone the repo, then download **Data v1** from Releases and unzip it at the repo root
     (see [data/README.md](data/README.md)).
   - Copy `.env.example` to `.env` and add your own LLM API key. Set a spending limit on
     that key first (see [docs/costs.md](docs/costs.md)).
4. **Read the brief.** [docs/data-spec.md](docs/data-spec.md) explains the company, the
   five verdicts, the database and the problem codes.
5. **Check the baseline.** Run `python evals/run_evals.py --baseline always-approve`.
   That's the score to beat.
6. **Pick your first issue.** Read [CONTRIBUTING.md](CONTRIBUTING.md), then comment on an
   issue to claim it.

## Ground rules

- Never commit `.env`, API keys, `data/out/` or notebooks with outputs.
- Agent code under `src/` must never read `evals/golden_set.csv` or import from `evals/`.
- Found a leaked key or a security problem? Follow [SECURITY.md](SECURITY.md). Don't open a public issue.
- Questions go to Discord or GitHub Discussions, not to issue comments.

## License

Apache 2.0. See [LICENSE](LICENSE).
