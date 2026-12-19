# Data

LedgerGuard uses one shared, synthetic dataset for the fictional company Halden
Group. Everyone builds their own system on the same files, so scores are comparable.

The data is **not stored in this repository**. Download it once from the project's
GitHub Releases page and unzip it at the repository root.

## Get the data

1. Open **Releases** on the repository page and find **Data v1**.
2. Download `ledgerguard-data-v1.zip`.
3. Unzip it in the root of your clone. It creates `data/out/`.
4. Check it:

```bash
ls data/out            # erp.db  docs  DATA_VERSION.txt  SHA256SUMS
ls data/out/docs       # contracts  invoices  policies  manifest.csv
```

`data/out/` is git-ignored. Never commit it.

## What you get

| Path | Contents |
| --- | --- |
| `data/out/erp.db` | SQLite database: vendors, items, users, purchase orders, goods receipts, payment register, invoice inbox |
| `data/out/docs/contracts/` | 30 supply agreements and 10 amendments (PDF) |
| `data/out/docs/policies/` | 8 finance policies (PDF) |
| `data/out/docs/invoices/` | 300 vendor invoices (PDF) |
| `data/out/docs/manifest.csv` | One row per document: type, business unit, confidentiality, version, format, pages |
| `evals/golden_set.csv` (in the repo) | 50 invoices with the correct verdict, payable amount and evidence |

## What you do not get

- **No starter code.** You get the data, the documents and the scoreboard. You write the system.
- **No answers for the other 250 invoices.** Maintainers keep them as a held-out test set for the end of the project.
- **No contract or policy tables.** Prices, discounts, validity, payment terms and rules exist only inside the PDFs.

## Rules

- Agent code under `src/` may read `data/out/erp.db` and `data/out/docs/` only.
- Agent code must never read `evals/golden_set.csv`. It is for scoring.
- Treat `erp.db` as read-only, except the `approvals` and `audit_log` tables, which your system writes.

Full description of the tables, documents and verdicts: [docs/data-spec.md](../docs/data-spec.md).
