# Bill Zyada Check

One line: check a shop bill line by line — was anything charged above MRP, and by how much?

This is a small prototype built on demo data only. It does not read bill photos yet, and it has not been tested on real bills — that test (50 real bills) comes before any claim that it works in a real shop.

## How to run

```bash
python3 check_bill.py        # checks demo_bill.csv, total extra ₹25
python3 tests/test_check_bill.py   # runs the tests (17 tests)
```

Or open `index.html` in a browser, upload a bill CSV (`item,mrp,charged,qty`), or click "Try the demo bill".

## Demo result

Atta ₹45 → ₹50 × 2 = ₹10 extra, mustard oil ₹180 → ₹195 = ₹15 extra, milk at MRP, sugar below MRP. Total extra: **₹25**. Bad rows are reported with a reason, never skipped quietly.

The lines add up to **₹364**. Pass the total printed on the bill to check it: `python3 check_bill.py 374` → "bill total is Rs. 10.0 higher than the lines". A bad line adds nothing to the total.

A second demo bill, `demo_bill_ok.csv`, has every line at or below MRP (rice and salt at MRP, dal and tea below it): total extra **₹0**, lines add up to **₹626**, and the printed total matches. Upload it on `index.html` to see the all-correct case.

A bad line (missing number, negative price, or blank item) is listed with its reason and adds nothing to the extra or the lines total.

A blank `qty` counts as one piece, so that line's extra is counted once.

A CSV with only the header row (`item,mrp,charged,qty`) and no bill lines gives total extra **₹0** and lines total **₹0** — no crash.

## Files

- `check_bill.py` — the checker: extra above MRP per line, bad rows with reasons, lines total vs printed total.
- `demo_bill.csv` — demo bill with ₹25 extra; `demo_bill_ok.csv` — demo bill with ₹0 extra.
- `index.html` — single page to upload a bill CSV in the browser.
- `tests/test_check_bill.py` — the tests.
