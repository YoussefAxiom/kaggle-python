import os
import tempfile
import unittest

import csv_summary

CSV = "name,price,qty,note\n" \
      "a,10,1,x\n" \
      "b,20,,y\n" \
      "c,,3,z\n" \
      "d,30,4,\n"


def write(text):
    handle = tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8")
    handle.write(text)
    handle.close()
    return handle.name


class CsvSummaryTest(unittest.TestCase):
    def setUp(self):
        self.path = write(CSV)
        self.header, self.rows = csv_summary.load(self.path)

    def tearDown(self):
        os.unlink(self.path)

    def test_row_and_column_count(self):
        self.assertEqual(len(self.rows), 4)
        self.assertEqual(len(self.header), 4)

    def test_empty_cells_are_skipped_not_counted_as_zero(self):
        summary = csv_summary.summarise(self.rows, ["price"])
        self.assertEqual(summary["price"]["count"], 3)
        self.assertEqual(summary["price"]["min"], 10.0)
        self.assertEqual(summary["price"]["max"], 30.0)
        self.assertEqual(summary["price"]["mean"], 20.0)

    def test_text_column_is_ignored(self):
        self.assertNotIn("name", csv_summary.summarise(self.rows))

    def test_mixed_column_keeps_only_the_numbers(self):
        rows = [{"v": "1"}, {"v": "x"}, {"v": "3"}]
        self.assertEqual(csv_summary.summarise(rows)["v"]["mean"], 2.0)

    def test_no_rows_gives_an_empty_summary(self):
        self.assertEqual(csv_summary.summarise([]), {})

    def test_main_prints_a_table_and_exits_zero(self):
        self.assertEqual(csv_summary.main([self.path]), 0)


if __name__ == "__main__":
    unittest.main()
