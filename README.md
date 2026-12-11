# Bill Zyada Check

One line: check a shop bill line by line — was anything charged above MRP, and by how much?

This is a small prototype built on demo data only. It does not read bill photos yet, and it has not been tested on real bills — that test (50 real bills) comes before any claim that it works in a real shop.

## How to run

```bash
python3 check_bill.py        # checks demo_bill.csv, total extra ₹25
python3 tests/test_check_bill.py
```

Or open `index.html` in a browser, upload a bill CSV (`item,mrp,charged,qty`), or click "Try the demo bill".

## Demo result

Atta ₹45 → ₹50 × 2 = ₹10 extra, mustard oil ₹180 → ₹195 = ₹15 extra, milk at MRP, sugar below MRP. Total extra: **₹25**. Bad rows are reported with a reason, never skipped quietly.

The lines add up to **₹364**. Pass the total printed on the bill to check it: `python3 check_bill.py 374` → "bill total is Rs. 10.0 higher than the lines". A bad line adds nothing to the total.
