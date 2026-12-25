import unittest

from mathkit.report import bullet_list, title_case_table


class BulletListTests(unittest.TestCase):
    def test_bullets(self):
        self.assertEqual(bullet_list(["a", "b"]), "- a\n- b")


class TitleCaseTableTests(unittest.TestCase):
    def test_single_title(self):
        result = title_case_table(["hello"])
        expected = "| Title |\n|---|\n| Hello |"
        self.assertEqual(result, expected)

    def test_multiple_titles(self):
        result = title_case_table(["hello world", "foo bar"])
        expected = "| Title |\n|---|\n| Hello World |\n| Foo Bar |"
        self.assertEqual(result, expected)

    def test_empty_list(self):
        result = title_case_table([])
        expected = "| Title |\n|---|"
        self.assertEqual(result, expected)

    def test_mixed_case(self):
        result = title_case_table(["hELLO wORLD"])
        expected = "| Title |\n|---|\n| Hello World |"
        self.assertEqual(result, expected)

    def test_no_trailing_newline(self):
        result = title_case_table(["test"])
        self.assertFalse(result.endswith("\n"))
