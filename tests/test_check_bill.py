# simple tests for Bill Zyada Check
import os
import sys

# make the main file importable from the tests folder
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from check_bill import check_csv, check_rows, check_total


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


def test_demo_bill_lines_total():
    # demo lines add up: 50x2 + 27 + 195 + 42 = 364
    path = os.path.join(os.path.dirname(__file__), "..", "demo_bill.csv")
    assert check_csv(path)["bill_total"] == 364


def test_printed_total_matching_lines():
    # printed total same as the lines: no difference
    report = check_rows([{"item": "Milk", "mrp": 27, "charged": 27, "qty": 1}])
    result = check_total(report, 27)
    assert result["match"] is True and result["difference"] == 0


def test_printed_total_higher_than_lines():
    # bill says 374 but the lines add up to 364: 10 extra hidden in the total
    path = os.path.join(os.path.dirname(__file__), "..", "demo_bill.csv")
    result = check_total(check_csv(path), 374)
    assert result["match"] is False and result["difference"] == 10


def test_printed_total_lower_than_lines():
    # bill says 350 but the lines add up to 364: total is 14 lower
    path = os.path.join(os.path.dirname(__file__), "..", "demo_bill.csv")
    result = check_total(check_csv(path), 350)
    assert result["match"] is False and result["difference"] == -14


def test_bad_row_not_counted_in_lines_total():
    # a bad line has no price, so it adds nothing to the total
    rows = [{"item": "Milk", "mrp": 27, "charged": 27, "qty": 1},
            {"item": "Soap", "mrp": "?", "charged": 30, "qty": 1}]
    assert check_rows(rows)["bill_total"] == 27


if __name__ == "__main__":
    # run every test one by one
    test_demo_bill_total_extra()
    test_at_or_below_mrp_is_not_extra()
    test_quantity_multiplies_extra()
    test_bad_row_is_reported_not_skipped()
    test_demo_bill_lines_total()
    test_printed_total_matching_lines()
    test_printed_total_higher_than_lines()
    test_printed_total_lower_than_lines()
    test_bad_row_not_counted_in_lines_total()
    print("9/9 tests pass")
