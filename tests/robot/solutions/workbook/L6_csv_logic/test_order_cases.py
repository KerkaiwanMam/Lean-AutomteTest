"""Unit tests for order_cases.py — no Robot Framework needed.

Run from tests/robot:
    python -m unittest discover -s solutions/workbook/L6_csv_logic -v
(discover puts that folder on sys.path, so "import order_cases" works without any path trick)
"""
import tempfile
import unittest
from pathlib import Path

from order_cases import (
    DataFileError,
    forbidden_id_chars,
    is_valid_quantity,
    read_csv_rows,
    read_order_cases,
    select_order_cases,
    split_ids,
)

COLUMNS = ["Test Case ID", "username", "product", "quantity", "coupon"]
REQUIRED = ["Test Case ID", "username", "product", "quantity"]
HEADER = ",".join(COLUMNS) + "\n"


class CsvTestCase(unittest.TestCase):
    """A fresh temporary folder per test. Files are written like Excel saves them: BOM + CRLF."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)

    def csv(self, text: str, name: str = "cases.csv", bom: bool = True) -> str:
        path = Path(self._tmp.name) / name
        path.write_bytes((b"\xef\xbb\xbf" if bom else b"") + text.replace("\n", "\r\n").encode("utf-8"))
        return str(path)

    def cases(self, body: str) -> list:
        return read_order_cases(self.csv(HEADER + body), COLUMNS, REQUIRED)

    def assertDataError(self, body: str, *fragments: str):
        with self.assertRaises(DataFileError) as cm:
            self.cases(body)
        for fragment in fragments:
            self.assertIn(fragment, str(cm.exception))


class ReadCsvRowsTests(CsvTestCase):
    def test_bom_is_not_part_of_the_first_column_name(self):
        rows = read_csv_rows(self.csv("Test Case ID,x\nTC-01,1\n"))
        self.assertEqual(list(rows[0]), ["Test Case ID", "x"])

    def test_file_without_bom_reads_the_same(self):
        self.assertEqual(
            read_csv_rows(self.csv("A,B\n1,2\n", bom=False)), read_csv_rows(self.csv("A,B\n1,2\n", "b.csv"))
        )

    def test_keys_and_values_are_trimmed(self):
        self.assertEqual(read_csv_rows(self.csv(" A , B \n  x  , 1 \n")), [{"A": "x", "B": "1"}])

    def test_rows_where_every_column_is_empty_are_dropped(self):
        rows = read_csv_rows(self.csv("A,B\n1,2\n\n,\n  ,  \n3,4\n"))
        self.assertEqual([r["A"] for r in rows], ["1", "3"])

    def test_quoted_comma_and_doubled_quote_stay_in_one_cell(self):
        rows = read_csv_rows(self.csv('A,B\n"x, y","27"" 4K"\n'))
        self.assertEqual(rows[0], {"A": "x, y", "B": '27" 4K'})

    def test_missing_file_names_the_path_and_the_starting_folder(self):
        with self.assertRaises(DataFileError) as cm:
            read_csv_rows("no/such/file.csv")
        self.assertIn("Order case file not found: no/such/file.csv", str(cm.exception))
        self.assertIn("relative path starts at the folder robot was run from", str(cm.exception))

    def test_error_class_tells_robot_to_hide_its_name(self):
        self.assertTrue(DataFileError.ROBOT_SUPPRESS_NAME)
        self.assertTrue(issubclass(DataFileError, AssertionError))


class ForbiddenIdCharsTests(unittest.TestCase):
    def test_plain_id_is_fine(self):
        self.assertEqual(forbidden_id_chars("TC-01 a_b"), "")

    def test_thai_text_is_fine(self):
        self.assertEqual(forbidden_id_chars("เคส 01"), "")

    def test_every_forbidden_char_is_found_once_and_sorted(self):
        self.assertEqual(forbidden_id_chars('a<b>c:d"e/f\\g|h?i*j::'), '"*/:<>?\\|')


class QuantityTests(unittest.TestCase):
    def test_boundaries(self):
        cases = {"0": False, "1": True, "99": True, "100": False}
        for text, expected in cases.items():
            with self.subTest(text=text):
                self.assertEqual(is_valid_quantity(text), expected)

    def test_not_whole_numbers(self):
        for text in ["", "1.5", "-1", "abc", " 1"]:
            with self.subTest(text=text):
                self.assertFalse(is_valid_quantity(text))


class ReadOrderCasesTests(CsvTestCase):
    def test_good_file_keeps_file_order(self):
        cases = self.cases("TC-02,jane,Agile Testing,2,SAVE10\nTC-01,customer,Agile Testing,1,\n")
        self.assertEqual([c["Test Case ID"] for c in cases], ["TC-02", "TC-01"])
        self.assertEqual(cases[0]["coupon"], "SAVE10")

    def test_optional_coupon_may_be_empty(self):
        self.assertEqual(self.cases("TC-01,customer,Agile Testing,1,\n")[0]["coupon"], "")

    def test_header_only(self):
        self.assertDataError("", "has a header but no data rows")

    def test_missing_column_is_listed_like_robot_prints_a_list(self):
        path = self.csv("Test Case ID,username,product,coupon\nTC-01,customer,Agile Testing,\n")
        with self.assertRaises(DataFileError) as cm:
            read_order_cases(path, COLUMNS, REQUIRED)
        self.assertIn("is missing column(s): ['quantity'] — the header must contain: ['Test Case ID',", str(cm.exception))

    def test_blank_required_value_names_line_and_column(self):
        self.assertDataError("TC-01,customer,Agile Testing,1,\nTC-02,,Agile Testing,1,\n",
                             'Line 3 of', '"username" is required but empty')

    def test_forbidden_char_in_id(self):
        self.assertDataError("TC:02,customer,Agile Testing,1,\n", 'Line 2 of', 'Test Case ID "TC:02" contains :')

    def test_duplicate_id_names_both_lines(self):
        self.assertDataError(
            "TC-01,customer,Agile Testing,1,\nTC-02,jane,Agile Testing,1,\nTC-01,jane,Agile Testing,2,\n",
            'Test Case ID "TC-01" appears twice', "(lines 2 and 4)",
        )

    def test_bad_quantity(self):
        self.assertDataError("TC-01,customer,Agile Testing,100,\n",
                             'Line 2 of', 'quantity "100" must be a whole number from 1 to 99')

    def test_first_problem_wins(self):
        # Row 1 has a bad quantity, row 2 a blank username: the message is about row 1
        self.assertDataError("TC-01,customer,Agile Testing,0,\nTC-02,,Agile Testing,1,\n", 'quantity "0"')

    def test_line_number_ignores_dropped_blank_rows_known_legacy_quirk(self):
        # The bad row is on line 4 of the file, but blank rows are dropped first: the message says 3.
        # This test pins the legacy behaviour. When the team decides to fix it, change the test FIRST.
        self.assertDataError("TC-01,customer,Agile Testing,1,\n\nTC-02,jane,Agile Testing,abc,\n", "Line 3 of")


class SelectOrderCasesTests(unittest.TestCase):
    CASES = [{"Test Case ID": i} for i in ["TC-01", "TC-02", "TC-03", "TC-04"]]

    def ids(self, cases):
        return [c["Test Case ID"] for c in cases]

    def test_split_ids_trims_and_skips_empty_parts(self):
        self.assertEqual(split_ids(" TC-01 ;TC-03;; "), ["TC-01", "TC-03"])

    def test_empty_selection_keeps_all(self):
        for ids in ["", "  ", ";", None]:
            with self.subTest(ids=ids):
                self.assertEqual(self.ids(select_order_cases(self.CASES, ids)), ["TC-01", "TC-02", "TC-03", "TC-04"])

    def test_result_is_in_file_order_not_in_selection_order(self):
        self.assertEqual(self.ids(select_order_cases(self.CASES, "TC-04; TC-01;")), ["TC-01", "TC-04"])

    def test_unknown_id_is_an_error_listing_what_exists(self):
        with self.assertRaises(DataFileError) as cm:
            select_order_cases(self.CASES, "TC-01;TC-9")
        self.assertEqual(
            str(cm.exception),
            "Test Case ID(s) not in the file: ['TC-9'] — available: ['TC-01', 'TC-02', 'TC-03', 'TC-04']",
        )


if __name__ == "__main__":
    unittest.main()
