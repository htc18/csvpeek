import unittest

from csvpeek.cleaner import clean_rows, dedupe, drop_empty_rows, format_table, normalize_headers


class NormalizeHeadersTest(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(normalize_headers(["Full Name", " E-mail ", "signup-source"]),
                         ["full_name", "e_mail", "signup_source"])

    def test_empty_and_duplicate(self):
        self.assertEqual(normalize_headers(["", "Name", "name"]),
                         ["column_1", "name", "name_2"])


class RowCleaningTest(unittest.TestCase):
    def test_drop_empty_rows(self):
        rows = [[" a ", ""], ["", "  "], ["b", "c"]]
        self.assertEqual(list(drop_empty_rows(rows)), [["a", ""], ["b", "c"]])

    def test_dedupe_keeps_first(self):
        self.assertEqual(list(dedupe([["a"], ["b"], ["a"]])), [["a"], ["b"]])

    def test_clean_rows(self):
        rows = [["Full Name", " E-mail "], [" Ada ", "ada@example.com"], ["", ""], ["Ada", "ada@example.com"]]
        self.assertEqual(clean_rows(rows), [["full_name", "e_mail"], ["Ada", "ada@example.com"]])


class FormatTest(unittest.TestCase):
    def test_aligns_columns(self):
        out = format_table([["a", "bb"], ["ccc", "d"]])
        self.assertEqual(out, "a    bb\nccc  d")

    def test_empty(self):
        self.assertEqual(format_table([]), "(empty)")


if __name__ == "__main__":
    unittest.main()
