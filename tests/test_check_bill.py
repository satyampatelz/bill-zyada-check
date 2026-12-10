# simple tests for Bill Zyada Check
import os
import sys

# make the main file importable from the tests folder
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from check_bill import check_csv, check_rows


def test_demo_bill_total_extra():
    # demo bill: atta extra 10 + oil extra 15 = 25
    path = os.path.join(os.path.dirname(__file__), "..", "demo_bill.csv")
    assert check_csv(path)["total_extra"] == 25


def test_at_or_below_mrp_is_not_extra():
    # charged at MRP or below it means no extra
    rows = [{"item": "Milk", "mrp": 27, "charged": 27, "qty": 1},
            {"item": "Sugar", "mrp": 45, "charged": 42, "qty": 1}]
    assert check_rows(rows)["total_extra"] == 0


def test_quantity_multiplies_extra():
    # 5 rupees extra on each of 3 pieces is 15
    rows = [{"item": "Biscuit", "mrp": 10, "charged": 15, "qty": 3}]
    assert check_rows(rows)["total_extra"] == 15


def test_bad_row_is_reported_not_skipped():
    # a line with no number is shown as bad, not hidden
    report = check_rows([{"item": "Soap", "mrp": "?", "charged": 30, "qty": 1}])
    assert len(report["bad_rows"]) == 1 and report["total_extra"] == 0


if __name__ == "__main__":
    # run every test one by one
    test_demo_bill_total_extra()
    test_at_or_below_mrp_is_not_extra()
    test_quantity_multiplies_extra()
    test_bad_row_is_reported_not_skipped()
    print("4/4 tests pass")
