# Week 01: Set up and build your first baseline

**Post your link by:** Saturday 26 December, 23:59 UTC
**Reference code published:** Sunday 27 December
**Reply with your gaps by:** Tuesday 29 December, 23:59 UTC

Away for the holidays? Post by Tuesday 29 December instead. Nobody falls behind this week.

## This week in one minute

Last year, a finance team approved every invoice that looked fine. They lost money on
wrong prices, short deliveries and duplicate bills. Your job over 12 weeks is to build the
system that catches these. This week you build the **simplest version that works end to
end** and get your first score.

| Part | What you do | Time |
| --- | --- | --- |
| A | Set up your machine, GitHub and the data | 1 to 2 hours |
| B | Solve two invoices by hand | 30 minutes |
| C | Build a baseline that gives a verdict for the 50 scored invoices | 4 to 8 hours |
| D | Score it, push it and share it | 30 minutes |

**Already experienced?** Skim Part A, do Part B anyway, then go straight to the broad brief
in Part C and try the "Want more?" section.

**New to GitHub or larger projects?** Follow every step. Each one ends with a check, so you
know it worked before moving on.

---

## Part A: Set up

### A1. Create a GitHub account

Sign up at https://github.com if you do not have an account. Pick a username you are happy
to show employers. Your work here becomes part of your public portfolio.

**Check:** you can sign in to GitHub.

### A2. Install Git and Python

- **Git:** download from https://git-scm.com/downloads
- **Python 3.11 or newer:** download from https://www.python.org/downloads
  (on Windows, tick **"Add Python to PATH"** during install)
- **A code editor:** VS Code is free and works well: https://code.visualstudio.com

Open a terminal (Mac: **Terminal**. Windows: **Git Bash**, installed with Git) and run:

```bash
git --version
python --version
```

On Mac, use `python3` if `python` does not work. Do the same in every later step.

**Check:** both commands print a version number. Python shows 3.11 or higher.

### A3. Tell Git who you are

Do this once. Use the email of your GitHub account.

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

### A4. Fork the repository

A **fork** is your own copy of the project on GitHub. You build your system there.

1. Open https://github.com/OneLeap-BuildSquad/ledgerguard
2. Click **Fork** (top right), then **Create fork**.
3. Keep it public, so others can learn from your work.

**Check:** you now have `github.com/<your-username>/ledgerguard`.

### A5. Clone your fork

**Cloning** downloads your fork to your computer. Go to the folder where you keep projects,
then run:

```bash
git clone https://github.com/<your-username>/ledgerguard.git
cd ledgerguard
```

**Check:** `ls` shows `README.md`, `src`, `evals` and `docs`.

From now on, run every command from inside this `ledgerguard` folder.

### A6. Create a virtual environment

A **virtual environment** keeps this project's packages separate from everything else on
your computer.

Mac or Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

Windows (Git Bash):

```bash
python -m venv .venv
source .venv/Scripts/activate
```

**Check:** your terminal line now starts with `(.venv)`. Run the activate command again each
time you open a new terminal.

### A7. Download the data

1. Download
   [ledgerguard-data-v1.zip](https://github.com/OneLeap-BuildSquad/ledgerguard/releases/download/data-v1/ledgerguard-data-v1.zip)
2. Move it into your `ledgerguard` folder.
3. Unzip it there:

```bash
unzip ledgerguard-data-v1.zip
```

On Windows you can right-click and choose **Extract All**. Make sure the result is
`ledgerguard/data/out/`, not `ledgerguard/ledgerguard-data-v1/data/out/`.

**Check:**

```bash
ls data/out          # erp.db  docs  DATA_VERSION.txt  SHA256SUMS
ls data/out/docs     # contracts  invoices  policies  manifest.csv
```

### A8. Get an API key and set a spending limit

You can use any model. Three options:

- **A paid API** (Anthropic, OpenAI, Google and others): set a monthly spending limit with
  your provider **before** your first call. 10 USD is plenty for this week.
- **A free tier** from a provider that offers one.
- **A local model**, for example with Ollama. Free, but slower and less accurate.

Then copy the example settings file and add your key:

```bash
cp .env.example .env
```

Open `.env` in your editor and paste your key after `LLM_API_KEY=`.

**Check:** run `git status`. `.env` must **not** appear in the list. If it does, stop and
ask in the help forum before you push anything.

### A9. Run the baseline

```bash
python evals/run_evals.py --baseline always-approve
```

**Check:** you see `verdict_accuracy_pct 40.0`. That is the score you get by approving every
invoice with no AI at all. Your job is to beat it.

### A10. Learn the four Git commands you will use every week

| Command | What it does |
| --- | --- |
| `git status` | Shows which files changed |
| `git add <file>` | Marks a file to be saved |
| `git commit -m "message"` | Saves a snapshot on your computer |
| `git push` | Sends your snapshots to your fork on GitHub |

The first time you push, Git asks you to sign in. GitHub does not accept your account
password here. The easiest fix is the GitHub CLI: install it from https://cli.github.com,
then run `gh auth login` and follow the prompts. GitHub Desktop also works.

---

## Part B: Solve two invoices by hand

Do this before writing any code. You cannot build a system for a job you have never done.

**Read the brief first:** [docs/data-spec.md](../data-spec.md). Focus on sections 2 and 3:
the five verdicts and the database tables.

**Look inside the database.** Use the free app **DB Browser for SQLite**
(https://sqlitebrowser.org), or run `sqlite3 data/out/erp.db` if you have it. Open the
tables `invoice_inbox`, `purchase_orders`, `po_lines`, `goods_receipts`, `grn_lines` and
`payments`.

**Now solve `INV-0002` and `INV-0001`.** For each one:

1. Open the PDF in `data/out/docs/invoices/`.
2. Find its purchase order in the database. What was ordered, and at what price?
3. Find the goods receipt. How much actually arrived?
4. Open the contract named on the purchase order in `data/out/docs/contracts/`.
   What price and discounts does it allow?
5. Decide: **Approve, Dispute, Reject, Hold or Escalate**? What amount should be paid?

**Check your answers** against those two rows in `evals/golden_set.csv`. Got one wrong? Read
the `explanation` column. That gap is exactly what your system must learn to close.

**Write down your steps.** The list of things you checked, in order, is the design of your
first system.

---

## Part C: Build your baseline

### The broad brief

Build a program that reads each of the 50 invoices in `evals/golden_set.csv`, decides a
verdict and a payable amount, and writes them to a CSV file with the columns
`invoice_id, verdict, payable`.

It does not need to be clever. It needs to **run from start to end**, so you can measure it
and improve it every week after this one.

A sensible first design:

1. **Read** the invoice PDF and get its text.
2. **Extract** the key fields with an LLM: vendor, PO number, vendor invoice number, invoice
   date, each line (item, quantity, unit price), tax and total. Ask for structured output
   that matches a schema, not free text.
3. **Look up** the purchase order, goods receipt and payments in the database.
4. **Check** with plain Python rules, not the LLM.
5. **Decide** a verdict and write one row to the CSV.

Your code goes in `src/ledgerguard/`. Your code must never read `evals/golden_set.csv`. Use
it only to choose which invoices to run and to score the result.

### Step by step

**C1. Install a few packages.** These are common choices. Use others if you prefer.

```bash
pip install pypdf pydantic python-dotenv
pip install <your provider's SDK>       # for example: anthropic, openai or google-genai
```

**C2. Read one PDF.** Write a small script that prints the text of `INV-0002.pdf`.

**Check:** you can see the invoice number and total in the output.

Some invoices are **scans**, so they print almost no text. That is expected. For this week,
give those the verdict **Escalate**. Week 5 deals with scans properly.

**C3. Make one LLM call.** Send that text to your model and ask for the fields from step 2
of the brief, as JSON that matches a Pydantic model.

**Check:** the fields you get back match the PDF. Compare them by eye.

**C4. Look up the database.** Use Python's built-in `sqlite3` module. For the PO number on
the invoice, fetch its lines from `po_lines` and the quantities received from `grn_lines`.

**Check:** the numbers match what you found by hand in Part B.

**C5. Add simple rules.** Start with these four. Each one is a single `if` in Python.

| If | Then |
| --- | --- |
| No purchase order found, or it belongs to another vendor | Reject, payable 0 |
| The same vendor invoice number is already in `payments` under a different `invoice_id` | Reject, payable 0 |
| A quantity billed is more than the quantity received | Dispute |
| Everything else | Approve, payable = invoice total |

These rules are incomplete on purpose. For example, the price you should pay comes from the
contract, not the purchase order, and contracts are PDFs. You will fix that in weeks 2 to 4.

**C6. Run all 50 invoices.** Loop over the invoice IDs in `evals/golden_set.csv` and write
`my_run.csv`. Try 5 invoices first, then all 50.

**C7. Score it.**

```bash
python evals/run_evals.py --predictions my_run.csv
```

**Check:** you get a score. Above 40% means you beat approving everything. Below 40% is fine
for week 1, as long as you know why.

**C8. Look at what went wrong.** Open your CSV next to `evals/golden_set.csv`. Pick three
invoices you got wrong and write one line each on why. This is the most useful 20 minutes
of the week.

**Using a coding agent?** Good. Give it this brief and your notes from Part B. Then read
every line it writes, and make sure you can explain it. You will be asked why you built it
this way.

---

## Part D: Score, push and share

1. Check no secrets are included:

   ```bash
   git status
   ```

   `.env` and `data/out/` must not be listed.

2. Save and push your work:

   ```bash
   git add src my_run.csv
   git commit -m "Week 1 baseline"
   git push
   ```

3. Open your fork on GitHub and check your code is there.
4. Post in the **Week 01** thread on Discord:

   ```text
   Week: 01
   Repo link:
   My score (verdict accuracy / missed-problem rate):
   Cost per invoice (estimate):
   ```

5. **Do not open the reference code until you have posted.**
6. When it comes out on Sunday, compare and reply to your own post by Tuesday, using the
   format in the [README](../../README.md#what-to-share).

---

## Done means

- [ ] The baseline command prints 40%
- [ ] You solved INV-0001 and INV-0002 by hand
- [ ] Your program writes a verdict for all 50 invoices
- [ ] Scored with `python evals/run_evals.py --predictions my_run.csv`
- [ ] You wrote down why three invoices went wrong
- [ ] No API keys, `.env` or `data/out/` in your repository
- [ ] Link and score posted in the Week 01 Discord thread

## Stuck?

| Problem | Try this |
| --- | --- |
| `python` not found | Use `python3`, or reinstall Python with "Add to PATH" ticked |
| `(.venv)` is missing | Run the activate command from step A6 again |
| `data/out` not found | You unzipped into an extra folder. See step A7 |
| Git asks for a password and refuses it | Run `gh auth login`. See step A10 |
| `.env` shows in `git status` | Do not commit. Ask in the help forum |
| The PDF gives no text | It is a scan. Give it Escalate this week |
| The model returns broken JSON | Use your provider's structured output feature with a schema |
| You pushed a key by mistake | Revoke the key with your provider at once, then follow [SECURITY.md](../../SECURITY.md) |

Still stuck? Post in the help forum with what you ran, the full error, and what you tried.
One question per thread.

## Want more?

- **Log every LLM call:** save the input, output, tokens and cost to a file in a folder you
  add to `.gitignore`. You will need this in week 9 anyway.
- **Calculate the payable amount for Dispute**, not just the verdict. Watch your amount
  accuracy rise.
- **Find the cost per invoice** for two different models, and compare it with the score.

## Keep it cheap

- Test on 5 invoices until the whole flow works. Then run all 50.
- Save each LLM answer to a local file and reuse it while you change your rules.
  Rules are free. Model calls are not.
- A small model is enough this week. One run on 50 invoices should cost well under 1 USD.

## New to this?

- Read: [The model is the only part you don't build](https://vault.theoneleap.com/five-building-blocks-ai-system/)
- Read: [Prompt engineering for reliable output](https://vault.theoneleap.com/prompt-engineering-reliable-ai-output/)
  (structured output)
- Read: [Working with an AI coding agent](https://vault.theoneleap.com/working-with-an-ai-coding-agent/)
- Git basics, 15 minutes: https://docs.github.com/en/get-started/start-your-journey/hello-world
