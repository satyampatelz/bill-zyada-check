# Bill Zyada Check - was anything charged above MRP?
import csv
import sys


def check_rows(rows):
    # check each bill line and collect the extra amount
    results = []
    bad_rows = []
    total_extra = 0.0
    bill_total = 0.0
    for number, row in enumerate(rows, start=2):
        try:
            # read the four values from this line
            item = str(row["item"]).strip()
            mrp = float(row["mrp"])
            charged = float(row["charged"])
            # a blank qty means one piece
            qty = float(str(row.get("qty") or "").strip() or 1)
        except (KeyError, TypeError, ValueError):
            # keep the bad line visible instead of skipping it quietly
            bad_rows.append({"row": number, "text": str(row), "reason": "item/mrp/charged/qty missing or not a number"})
            continue
        if not item or mrp < 0 or charged < 0 or qty <= 0:
            # a blank item or a negative price cannot be checked honestly
            bad_rows.append({"row": number, "text": str(row), "reason": "item blank, or price/qty not positive"})
            continue
        # extra is only the part charged above MRP
        extra = max(0.0, charged - mrp) * qty
        total_extra += extra
        bill_total += charged * qty
        results.append({"item": item, "mrp": mrp, "charged": charged, "qty": qty, "extra": extra})
    return {"lines": results, "bad_rows": bad_rows, "total_extra": total_extra, "bill_total": bill_total}


def check_total(report, printed_total):
    # compare the sum of the lines with the total printed on the bill
    try:
        printed = float(printed_total)
    except (TypeError, ValueError):
        # a missing or unreadable printed total cannot be compared
        return {"printed_total": None, "lines_total": report["bill_total"], "difference": None,
                "match": False, "note": "printed total is missing or not a number"}
    difference = round(printed - report["bill_total"], 2)
    if difference == 0:
        note = "total matches the lines"
    elif difference > 0:
        note = "bill total is Rs. " + str(difference) + " higher than the lines"
    else:
        note = "bill total is Rs. " + str(-difference) + " lower than the lines"
    return {"printed_total": printed, "lines_total": report["bill_total"], "difference": difference,
            "match": difference == 0, "note": note}


def check_csv(path):
    # read a bill CSV file and check it
    with open(path, newline="", encoding="utf-8") as file:
        return check_rows(list(csv.DictReader(file)))


if __name__ == "__main__":
    # run the demo bill and print one line per item
    report = check_csv("demo_bill.csv")
    for line in report["lines"]:
        print(line["item"], "MRP", line["mrp"], "charged", line["charged"], "extra", line["extra"])
    print("Total extra:", report["total_extra"])
    print("Lines total:", report["bill_total"])
    print("Bad rows:", len(report["bad_rows"]))
    if len(sys.argv) > 1:
        # an extra argument is the total printed on the bill
        print(check_total(report, sys.argv[1])["note"])
