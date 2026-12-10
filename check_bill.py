# Bill Zyada Check - was anything charged above MRP?
import csv


def check_rows(rows):
    # check each bill line and collect the extra amount
    results = []
    bad_rows = []
    total_extra = 0.0
    for number, row in enumerate(rows, start=2):
        try:
            # read the four values from this line
            item = str(row["item"]).strip()
            mrp = float(row["mrp"])
            charged = float(row["charged"])
            qty = float(row.get("qty") or 1)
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
        results.append({"item": item, "mrp": mrp, "charged": charged, "qty": qty, "extra": extra})
    return {"lines": results, "bad_rows": bad_rows, "total_extra": total_extra}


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
    print("Bad rows:", len(report["bad_rows"]))
