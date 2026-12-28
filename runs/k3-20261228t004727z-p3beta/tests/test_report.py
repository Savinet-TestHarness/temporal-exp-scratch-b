import unittest

from mathkit.report import bullet_list, title_case_table


class BulletListTests(unittest.TestCase):
    def test_bullets(self):
        self.assertEqual(bullet_list(["a", "b"]), "- a\n- b")


class TitleCaseTableTests(unittest.TestCase):
    def test_single_title(self):
        result = title_case_table(["hello world"])
        self.assertEqual(result, "| Title |\n|---|\n| Hello World |")

    def test_multiple_titles(self):
        result = title_case_table(["hello world", "foo bar"])
        self.assertEqual(result, "| Title |\n|---|\n| Hello World |\n| Foo Bar |")

    def test_empty_list(self):
        result = title_case_table([])
        self.assertEqual(result, "| Title |\n|---|")

    def test_mixed_case(self):
        result = title_case_table(["HELLO", "wOrLd"])
        self.assertEqual(result, "| Title |\n|---|\n| Hello |\n| World |")
