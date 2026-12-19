# LedgerGuard

A 12-week, build-in-public project. You build a multi-agent AI system that checks vendor
invoices against contracts, purchase orders and company policy, decides what should be
paid, and proves why.

**Everyone builds their own LedgerGuard.** There are no teams. We all get the same weekly
task, the same data and the same scoreboard, and we learn by comparing our work.

- **Starts:** Monday 21 December 2026
- **Cost to join:** free. You bring your own LLM API key or run a local model
- **You need:** working Python. Any model and any SDK is fine
- **The story behind it:** [read the problem statement](https://vault.theoneleap.com/multi-agent-ai-project/)

## What you get, and what you build

**You get**

- 300 invoices, 40 contract documents, 8 finance policies and an ERP database
- 50 invoices with the correct answers, and a scoring script
- One task every week
- Our reference code each week, **after** you have shared yours

**You build** the whole system, in your own fork.

There is no starter code. That is deliberate.

## How each week works

| When (UTC) | What happens |
| --- | --- |
| **Monday** | We post the weekly task in [docs/weekly](docs/weekly/) and on Discord |
| **By Saturday** | You post your GitHub link and score in that week's Discord thread |
| **Sunday** | We publish our reference code for the week in [reference](reference/) |
| **By Tuesday** | You compare, then reply with your gaps, your learning and where you got stuck |

We then answer the most common problems for everyone, in one post or video.

Fell behind? Carry on from the last week you finished. You can post late.

## What to share

**1. By Saturday, before you open the reference code:**

```text
Week:
Repo link:
My score (verdict accuracy / missed-problem rate):
Cost per invoice (estimate):
```

**2. By Tuesday, as a reply to your own post:**

```text
My score / reference score:
Biggest gap I found:
What I learned:
What I did better than the reference (optional, with the result):
What I will change:
Where I am stuck:
```

**Our reference code is one way to solve the problem, not the best way.** If yours scores
higher, costs less or runs faster, show us how. We may add your idea to the reference code
and credit you, if you agree.

**What to expect from us:** we cannot review every repository. You get a score, reference
code and answers to the most common problems each week. Individual code review is not
included.

## Set up (do this first)

You need Git and Python 3.11.

1. **Join Discord** and introduce yourself: https://discord.gg/VgGEagER6C
2. **Fork this repository** and keep your fork public, so others can learn from it.
3. **Clone your fork:**

   ```bash
   git clone https://github.com/<your-username>/ledgerguard.git
   cd ledgerguard
   ```

4. **Download the data.** Get
   [ledgerguard-data-v1.zip](https://github.com/OneLeap-BuildSquad/ledgerguard/releases/download/data-v1/ledgerguard-data-v1.zip)
   and unzip it at the root of your clone. Check it with [data/README.md](data/README.md).
5. **Add your API key.** Set a spending limit with your provider first
   ([docs/costs.md](docs/costs.md)). Then copy `.env.example` to `.env` and put your key there.
6. **Run the baseline:**

   ```bash
   python evals/run_evals.py --baseline always-approve
   ```

   You should see 40% verdict accuracy. That is what you get by approving every invoice,
   with no AI at all. It is the score to beat.
7. **Read the brief:** [docs/data-spec.md](docs/data-spec.md) explains the company, the five
   verdicts, the database and the problem codes.

## Score your work

Save your results as a CSV with the columns `invoice_id, verdict, payable`, then run:

```bash
python evals/run_evals.py --predictions my_run.csv
```

Scoring is free and runs on your machine. Scores are self-reported, so use them to measure
your own progress.

## Where things go

| Folder | What it is for |
| --- | --- |
| `src/ledgerguard/`, `tests/` | **Your code**, in your fork |
| `docs/weekly/` | The weekly tasks |
| `reference/` | Our code for each week, published on Sunday |
| `data/`, `docs/data-spec.md` | The dataset and what it means |
| `evals/` | The 50 answers and the scoring script |

To get each new task and reference, open your fork on GitHub, click **Sync fork**, then run
`git pull`. Keep your own work out of `docs/weekly/`, `reference/`, `data/` and `evals/`, so
syncing stays easy.

## Ground rules

- Never commit `.env`, API keys, `data/out/` or notebooks with outputs. Your fork is public.
- Check your repository for keys every time, before you post the link.
- Your code must never read `evals/golden_set.csv` or import from `evals/`.
- Post your own work before opening the reference code for that week.
- Used someone's idea or code? Say whose it was.
- Questions go to Discord. Leaked key or security problem? Follow [SECURITY.md](SECURITY.md).

Spotted a mistake in the data, docs or scoring script? See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Apache 2.0. See [LICENSE](LICENSE).
