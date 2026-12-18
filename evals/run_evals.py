"""Score LedgerGuard decisions against the golden set.

    python evals/run_evals.py                              # baseline, or evals/predictions.csv if present
    python evals/run_evals.py --predictions my_run.csv     # score your pipeline
    python evals/run_evals.py --baseline always-approve    # the score to beat

A predictions file is a CSV with the columns: invoice_id, verdict, payable
(leave payable empty for Hold and Escalate).

This file is the scoreboard. Agent code under src/ must never import it or read
the golden set.
"""

import argparse
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
VERDICTS = {"Approve", "Dispute", "Reject", "Hold", "Escalate"}
PAYABLE_VERDICTS = {"Approve", "Dispute", "Reject"}


def load_csv(path):
    with open(path, newline="") as f:
        return {row["invoice_id"]: row for row in csv.DictReader(f)}


def always_approve(truth):
    """No-AI baseline: pay every invoice exactly as billed."""
    return {
        inv: {"verdict": "Approve", "payable": row["billed_total"]}
        for inv, row in truth.items()
    }


def pct(part, whole):
    return round(100 * part / whole, 1) if whole else 0.0


def score(truth, preds):
    verdict_ok = amount_ok = amount_n = false_alarm = good_n = missed = bad_n = 0
    for inv, t in truth.items():
        p = preds.get(inv, {"verdict": "", "payable": ""})
        verdict_ok += p["verdict"] == t["verdict"]
        if t["verdict"] in PAYABLE_VERDICTS:
            amount_n += 1
            try:
                amount_ok += abs(float(p["payable"]) - float(t["expected_payable"])) < 0.01
            except (TypeError, ValueError):
                pass
        if t["verdict"] == "Approve":
            good_n += 1
            false_alarm += p["verdict"] != "Approve"
        else:
            bad_n += 1
            missed += p["verdict"] == "Approve"
    return {
        "invoices_scored": len(truth),
        "answered": sum(1 for inv in truth if inv in preds),
        "verdict_accuracy_pct": pct(verdict_ok, len(truth)),
        "amount_accuracy_pct": pct(amount_ok, amount_n),
        "missed_problem_rate_pct": pct(missed, bad_n),
        "false_alarm_rate_pct": pct(false_alarm, good_n),
    }


def main():
    ap = argparse.ArgumentParser(description="Score decisions against the golden set.")
    ap.add_argument("--truth", type=Path, default=HERE / "golden_set.csv",
                    help="answer file (default: evals/golden_set.csv)")
    ap.add_argument("--predictions", type=Path)
    ap.add_argument("--baseline", choices=["always-approve"])
    args = ap.parse_args()

    truth = load_csv(args.truth)
    default_preds = HERE / "predictions.csv"
    if args.predictions:
        preds, label = load_csv(args.predictions), str(args.predictions)
    elif args.baseline or not default_preds.exists():
        preds, label = always_approve(truth), "baseline: always approve"
    else:
        preds, label = load_csv(default_preds), str(default_preds)

    bad = sorted({p["verdict"] for p in preds.values()} - VERDICTS)
    if bad:
        print(f"Unknown verdicts in predictions: {bad}. Use one of {sorted(VERDICTS)}.",
              file=sys.stderr)
        return 1
    print(f"Scoring {label}")
    for key, value in score(truth, preds).items():
        print(f"  {key:26} {value}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
