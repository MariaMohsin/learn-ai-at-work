"""Build Copperleaf's month-end receivables report, as instructions.md says.

Usage: python build_report.py YYYY-MM-DD
"""
import csv
import re
import sys
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

# Paths hang off this file so the run gives the same result from any folder.
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
INVOICES = "copperleaf/invoices.csv"
PAYMENTS = "copperleaf/payments-week-44.csv"
CUSTOMERS = "copperleaf/customers.csv"
POLICY = "copperleaf/policies/credit-and-collections-policy.md"
CORRECTIONS = "step-09-month-end-setup/work/month-end/corrections.csv"
BANDS = ["not yet due", "1-30", "31-60", "61-90", "over 90"]


def rows(path):
    with open(ROOT / path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def money(x):
    return f"{x:,.2f}"


def table(head, body):
    if not body:
        return ["None."]
    lines = ["| " + " | ".join(head) + " |", "|" + " --- |" * len(head)]
    return lines + ["| " + " | ".join(str(c) for c in r) + " |" for r in body]


def band(days):
    if days <= 0:
        return "not yet due"
    if days <= 30:
        return "1-30"
    if days <= 60:
        return "31-60"
    return "61-90" if days <= 90 else "over 90"


def apply_payments(invoices, customers, payments, corrections):
    # Money is held as Decimal so that "matches exactly" means to the penny.
    open_amt = {n: Decimal(i["amount"]) - Decimal(i["amount_paid"])
                for n, i in invoices.items()}
    left = {p: Decimal(r["amount"]) for p, r in payments.items()}
    confirmed = set()

    # A person's confirmation outranks automatic matching, so it goes first.
    for c in corrections:
        pid, inv, amt = c["payment_id"], c["invoice_no"], Decimal(c["amount"])
        # A bad row means the file cannot be trusted, so no report is made.
        if pid not in left or inv not in open_amt:
            sys.exit(f"STOPPED: corrections.csv names unknown {pid} or {inv}")
        if amt <= 0 or amt > left[pid] or amt > open_amt[inv]:
            sys.exit(f"STOPPED: corrections.csv amount wrong for {pid} / {inv}")
        left[pid] -= amt
        open_amt[inv] -= amt
        confirmed.add(pid)

    # A fixed order decides which of two identical payments is the duplicate.
    for pid, p in sorted(payments.items(),
                         key=lambda x: (x[1]["date_received"], x[0])):
        if pid in confirmed:
            continue
        inv = invoices.get(p["reference"])
        # Disputed invoices are not "Open", so only a correction can pay them.
        if (inv and inv["status"] == "Open"
                and customers[inv["customer_id"]]["name"] == p["payer_name"]
                and open_amt[p["reference"]] == left[pid]):
            open_amt[p["reference"]] = Decimal(0)
            left[pid] = Decimal(0)
    return open_amt, left, confirmed


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python build_report.py YYYY-MM-DD")
    run = date.fromisoformat(sys.argv[1])

    invoices = {r["invoice_no"]: r for r in rows(INVOICES)}
    customers = {r["customer_id"]: r for r in rows(CUSTOMERS)}
    payments = {r["payment_id"]: r for r in rows(PAYMENTS)}
    corrections = rows(CORRECTIONS)
    version = re.search(r"^\| Version \| *([^|]+?) *\|",
                        (ROOT / POLICY).read_text(encoding="utf-8"), re.M)
    if not version:
        sys.exit("STOPPED: no version found in the policy file")

    open_amt, left, confirmed = apply_payments(
        invoices, customers, payments, corrections)

    items = []
    for n, amt in sorted(open_amt.items()):
        if amt > 0:
            i = invoices[n]
            items.append({
                "no": n, "cid": i["customer_id"], "amt": amt,
                "days": (run - date.fromisoformat(i["due_date"])).days,
                "disputed": i["status"] == "Disputed",
            })

    total = sum((x["amt"] for x in items), Decimal(0))
    disputed = [x for x in items if x["disputed"]]
    disputed_total = sum((x["amt"] for x in disputed), Decimal(0))
    bands = {b: Decimal(0) for b in BANDS}
    for x in items:
        if not x["disputed"]:
            bands[band(x["days"])] += x["amt"]
    # Refuse to write a report whose own figures disagree.
    if sum(bands.values()) + disputed_total != total:
        sys.exit("STOPPED: bands plus disputed do not equal total open")

    balance = {}
    for x in items:
        balance[x["cid"]] = balance.get(x["cid"], Decimal(0)) + x["amt"]
    name = lambda cid: customers[cid]["name"]
    limit = lambda cid: Decimal(customers[cid]["credit_limit"])

    unallocated = []
    for pid, amt in sorted(left.items()):
        if amt > 0:
            p = payments[pid]
            why = ("remainder after confirmed amount" if pid in confirmed
                   else "no exact match")
            unallocated.append(
                [pid, p["payer_name"], p["reference"], money(amt), why])
    unallocated_total = sum((v for v in left.values() if v > 0), Decimal(0))

    largest = sorted(balance, key=lambda c: (-balance[c], c))[:5]

    holds = []
    for cid in sorted(balance):
        reasons = [f"{x['no']} is {x['days']} days overdue"
                   + (" (disputed)" if x["disputed"] else "")
                   for x in items if x["cid"] == cid and x["days"] > 60]
        if balance[cid] > limit(cid) * Decimal("1.10"):
            reasons.append("balance is more than 10% over the limit")
        if reasons:
            holds.append([cid, name(cid), money(balance[cid]),
                          money(limit(cid)), "; ".join(reasons)])

    # 60 is included: policy 5.1 and 4.1 disagree on that day, so it is flagged.
    # Disputed invoices are left out because policy 6.2 stops their reminders.
    notices = [[x["no"], name(x["cid"]), money(x["amt"]), x["days"],
                "check: 5.1 says hold at 60, 4.1 says over 60"
                if x["days"] == 60 else ""]
               for x in items if 45 <= x["days"] <= 60 and not x["disputed"]]

    # Named for the month that has just ended, so later months don't overwrite.
    month = (run.replace(day=1) - timedelta(days=1)).strftime("%B")
    year = (run.replace(day=1) - timedelta(days=1)).year
    out = [
        f"# Month-end receivables report: {month} {year}",
        "",
        "DRAFT. Nothing has been sent. A person reviews this before it is used.",
        "",
        f"- Run date: {run.isoformat()}",
        f"- Policy version: {version.group(1)}",
        "- Inputs:",
        *[f"  - {p}" for p in
          (INVOICES, PAYMENTS, CUSTOMERS, POLICY, CORRECTIONS)],
        "",
        f"## Total open: {money(total)}",
        "",
        "## Totals by band",
        "",
        *table(["Band", "Amount"],
               [[b, money(v)] for b, v in bands.items()]
               + [["Bands total", money(sum(bands.values()))],
                  ["Disputed (outside the bands)", money(disputed_total)],
                  ["Total open", money(total)]]),
        "",
        f"## Disputed total: {money(disputed_total)}",
        "",
        *table(["Invoice", "Customer", "Amount", "Days overdue"],
               [[x["no"], name(x["cid"]), money(x["amt"]), max(x["days"], 0)]
                for x in disputed]),
        "",
        f"## Unallocated payments: {money(unallocated_total)}",
        "",
        *table(["Payment", "Payer", "Reference", "Amount", "Why"], unallocated),
        "",
        "## Five largest balances against credit limits",
        "",
        *table(["Customer", "Balance", "Limit", "Limit used"],
               [[name(c), money(balance[c]), money(limit(c)),
                 f"{balance[c] / limit(c):.0%}"] for c in largest]),
        "",
        "## Accounts that meet the hold rule (policy 4.1)",
        "",
        "Meeting the rule is not a hold. The Finance Manager approves holds.",
        "",
        *table(["ID", "Customer", "Balance", "Limit", "Reason"], holds),
        "",
        "## Invoices at the 45-day final-notice stage (45 to 60 days)",
        "",
        "The Finance Manager signs and sends any final notice.",
        "",
        *table(["Invoice", "Customer", "Amount", "Days overdue", "Note"],
               notices),
        "",
    ]
    target = HERE / f"{month.lower()}-report.md"
    target.write_text("\n".join(out), encoding="utf-8", newline="\n")
    print(f"Wrote {target.name}: total open {money(total)}, "
          f"unallocated {money(unallocated_total)}")


if __name__ == "__main__":
    main()
