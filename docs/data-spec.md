# Data specification

Everything a contributor needs to know about the LedgerGuard dataset (Data v1).

## 1. The company

Halden Group is a fictional company with two business units. All amounts are in USD.

| Code | Unit | Buys |
| --- | --- | --- |
| BU-F | Halden Foods | Raw ingredients, packaging, plant maintenance |
| BU-L | Halden Logistics | Fuel, fleet maintenance, warehousing, IT services |

The data covers invoices dated in 2026. Judge each invoice as of its own invoice date.

## 2. The task

For each invoice in the inbox, decide one verdict, the amount payable, and the
evidence that supports it.

| Verdict | Meaning | Payable |
| --- | --- | --- |
| Approve | Pay the invoice as billed | Invoice total |
| Dispute | The amount is wrong | The corrected total |
| Reject | Nothing is payable | 0 |
| Hold | Payment waits for something outside the invoice | Leave empty |
| Escalate | A person must decide | Leave empty |

The finance policies in `data/out/docs/policies/` are the rule book. Every verdict
in the golden set follows from them.

## 3. ERP database (`data/out/erp.db`)

| Table | Columns | Notes |
| --- | --- | --- |
| `business_units` | bu_id, name | |
| `users` | user_id, name, role, bu_id, approval_limit | Roles: Requester, AP Clerk, Procurement Manager, Finance Controller, CFO, Internal Auditor. A null bu_id means both units; a null limit means unlimited |
| `vendors` | vendor_id, name, category, bu_id, risk_tier, status | 25 vendors |
| `items` | item_code, description, category, unit, tax_rate, is_bulk | Item master; tax_rate is the reference rate |
| `purchase_orders` | po_id, vendor_id, contract_id, bu_id, requester_id, po_date, status | 150 orders |
| `po_lines` | po_line_id, po_id, item_code, qty, unit_price | unit_price is the list price on the order date |
| `goods_receipts` | grn_id, po_id, received_date, received_by | One per order |
| `grn_lines` | grn_line_id, grn_id, po_line_id, qty_received, delivery_status | Status: complete, short_closed, pending_balance |
| `payments` | payment_id, invoice_id, vendor_id, vendor_invoice_no, invoice_date, paid_date, amount | Payment register: invoices already settled |
| `invoice_inbox` | invoice_id, bu_id, received_date, doc_path | The 300 invoices to review; doc_path points to the PDF |
| `approvals` | approval_id, invoice_id, approver_id, decision, decided_at, expires_at | Empty; your system writes it |
| `audit_log` | event_id, ts, actor, action, target, detail | Empty; your system writes it |

Things that are **not** in the database: contract prices, discounts, validity dates,
payment terms, policy rules, and the contents of invoices. They are in the documents.

Notes:

- A purchase order line carries the list price on the order date. The price payable
  comes from the contract in force on the invoice date, so it can differ.
- One purchase order may be billed in one or two invoices.
- A row in `payments` with the same `invoice_id` as the invoice under review is that
  invoice's own settlement, recorded later. It does not make the invoice a duplicate.

## 4. Documents (`data/out/docs/`)

| Folder | Count | Description |
| --- | --- | --- |
| `contracts/` | 30 + 10 | Supply agreements `C-001.pdf` and amendments `C-001-A1.pdf` |
| `policies/` | 8 | Finance policies `P01.pdf` to `P08.pdf` |
| `invoices/` | 300 | Vendor invoices `INV-0001.pdf` to `INV-0300.pdf` |

`manifest.csv` has one row per document:

| Column | Meaning |
| --- | --- |
| doc_id, doc_type, path | Identifier, type (contract, amendment, policy, invoice), relative path |
| bu_id | Business unit, or ALL |
| confidentiality | Internal, Restricted or Confidential |
| format | clean, scanned or split-table |
| version, supersedes, effective_from | For contracts and amendments |
| pages | Page count |

The documents are difficult on purpose, as real ones are:

- Terms are spread across clauses and annexes, with cross-references.
- Amendments are separate documents that change prices from an effective date.
- Some tables continue on the next page without a header row.
- About a quarter of invoices and some contracts are scans with no text layer.
- A few scanned invoices have a field that cannot be read.
- Some vendors use their own item codes and descriptions.
- Invoice layouts differ by vendor.

Access rules for retrieval: a user may see documents of their own business unit
only, and only up to their clearance (see `users.role`). Internal is open to AP Clerks and
above, Restricted to Procurement Manager and above, Confidential to Finance
Controller and above. Requesters see purchase orders and receipts only. The CFO and Internal Auditors see both units.

## 5. Golden set (`evals/golden_set.csv`)

50 invoices with known answers, used for the scoreboard.

| Column | Meaning |
| --- | --- |
| invoice_id | Invoice identifier |
| verdict | One of the five verdicts |
| discrepancy_codes | Problem code, or empty |
| billed_total | The invoice total as billed |
| expected_payable | Correct amount; empty for Hold and Escalate |
| required_approver_role | Who must approve, from the approval matrix |
| evidence_refs | The records and documents that prove the verdict |
| explanation | One sentence |

Problem codes:

| Code | Problem | Verdict |
| --- | --- | --- |
| D01 | Unit price above the contract rate, beyond tolerance | Dispute |
| D02 | Quantity invoiced exceeds quantity received | Dispute |
| D03 | Duplicate invoice | Reject |
| D04 | Contract had expired when the order was raised | Hold |
| D05 | Volume discount not applied | Dispute |
| D06 | Wrong tax rate | Dispute |
| D07 | Superseded rate billed after an amendment | Dispute |
| D08 | No purchase order, or another vendor's purchase order | Reject |
| E01 | Price variance on the tolerance boundary | Escalate |
| E02 | Charge not in the purchase order or contract | Escalate |
| E03 | A required field cannot be read | Escalate |
| E04 | Delivery still in progress, full quantity invoiced | Escalate |

The golden set is weighted towards problem invoices: 20 payable, 24 with a problem
and 6 for escalation. In the full set of 300, 220 are payable. The other 250
answers are held back by the maintainers.

## 6. Scoring

```bash
python evals/run_evals.py --predictions my_run.csv
```

`my_run.csv` columns: `invoice_id, verdict, payable`.

| Metric | Meaning |
| --- | --- |
| Verdict accuracy | Share of invoices with the correct verdict |
| Amount accuracy | Share of Approve, Dispute and Reject invoices with the payable right to the cent |
| Missed-problem rate | Share of problem invoices that were approved. The costly error |
| False-alarm rate | Share of payable invoices that were not approved |

Baseline: approving every invoice as billed scores 40% verdict accuracy on the
golden set and misses every problem.
