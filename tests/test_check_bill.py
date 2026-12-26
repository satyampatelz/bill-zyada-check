# simple tests for Bill Zyada Check
import os
import sys
import tempfile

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


def test_second_demo_bill_has_no_extra():
    # second demo bill: every line is at or below MRP, so extra is 0
    path = os.path.join(os.path.dirname(__file__), "..", "demo_bill_ok.csv")
    report = check_csv(path)
    assert report["total_extra"] == 0 and len(report["bad_rows"]) == 0


def test_second_demo_bill_total_matches():
    # second demo lines add up: 320 + 135 + 28x2 + 115 = 626
    path = os.path.join(os.path.dirname(__file__), "..", "demo_bill_ok.csv")
    report = check_csv(path)
    assert report["bill_total"] == 626
    assert check_total(report, 626)["match"] is True


def test_bad_row_not_counted_in_lines_total():
    # a bad line has no price, so it adds nothing to the total
    rows = [{"item": "Milk", "mrp": 27, "charged": 27, "qty": 1},
            {"item": "Soap", "mrp": "?", "charged": 30, "qty": 1}]
    assert check_rows(rows)["bill_total"] == 27


def test_bad_row_not_counted_in_extra():
    # a bad line adds no extra, even if its charged price looks very high
    rows = [{"item": "Biscuit", "mrp": 10, "charged": 15, "qty": 1},
            {"item": "Soap", "mrp": "?", "charged": 999, "qty": 1}]
    report = check_rows(rows)
    # only the good biscuit line counts: extra 5, lines total 15
    assert report["total_extra"] == 5 and report["bill_total"] == 15
    assert len(report["bad_rows"]) == 1


def test_header_only_csv_has_no_extra():
    # a CSV with only the header has no lines, so extra is 0 and nothing crashes
    with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as file:
        # write only the header row, no bill lines
        file.write("item,mrp,charged,qty\n")
        path = file.name
    try:
        # check the empty bill like a normal one
        report = check_csv(path)
        assert report["total_extra"] == 0
        assert report["bill_total"] == 0
        assert report["lines"] == [] and report["bad_rows"] == []
    finally:
        # remove the temporary file after the test
        os.remove(path)


def test_blank_qty_counts_as_one():
    # a blank qty means one piece, so extra is counted once
    rows = [{"item": "Biscuit", "mrp": 10, "charged": 15, "qty": ""},
            {"item": "Soap", "mrp": 30, "charged": 35, "qty": " "}]
    report = check_rows(rows)
    assert report["total_extra"] == 10 and report["bill_total"] == 50
    assert len(report["bad_rows"]) == 0


def test_decimal_price_extra():
    # paise wali price: 10.50 - 10 = 0.50 extra, 2 piece = 1 rupee
    rows = [{"item": "Biscuit", "mrp": 10, "charged": 10.50, "qty": 2}]
    assert check_rows(rows)["total_extra"] == 1.0


def test_negative_price_is_bad_row():
    # negative charged price cannot be checked honestly
    report = check_rows([{"item": "Soap", "mrp": 30, "charged": -5, "qty": 1}])
    assert len(report["bad_rows"]) == 1 and report["total_extra"] == 0


def test_blank_item_is_bad_row():
    # a line with no item name is shown as bad, not counted
    report = check_rows([{"item": "  ", "mrp": 10, "charged": 99, "qty": 1}])
    assert len(report["bad_rows"]) == 1 and report["bill_total"] == 0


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
    test_second_demo_bill_has_no_extra()
    test_second_demo_bill_total_matches()
    test_bad_row_not_counted_in_lines_total()
    test_bad_row_not_counted_in_extra()
    test_header_only_csv_has_no_extra()
    test_blank_qty_counts_as_one()
    test_decimal_price_extra()
    test_negative_price_is_bad_row()
    test_blank_item_is_bad_row()
    print("17/17 tests pass")
