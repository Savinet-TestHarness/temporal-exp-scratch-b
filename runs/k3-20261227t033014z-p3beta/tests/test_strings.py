import unittest

from mathkit.strings import normalize_space, truncate


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class TruncateTests(unittest.TestCase):
    def test_text_shorter_than_width(self):
        self.assertEqual(truncate("abc", 10), "abc")

    def test_text_equal_to_width(self):
        self.assertEqual(truncate("abcde", 5), "abcde")

    def test_text_longer_than_width(self):
        self.assertEqual(truncate("abcdefgh", 6), "abc...")

    def test_exact_width(self):
        result = truncate("abcdefgh", 6)
        self.assertEqual(len(result), 6)

    def test_minimum_width(self):
        result = truncate("abcdef", 3)
        self.assertEqual(result, "...")
        self.assertEqual(len(result), 3)

    def test_width_less_than_3_raises_error(self):
        with self.assertRaises(ValueError):
            truncate("text", 2)

    def test_width_zero_raises_error(self):
        with self.assertRaises(ValueError):
            truncate("text", 0)

    def test_empty_string(self):
        self.assertEqual(truncate("", 5), "")

    def test_longer_text_multiple_chars(self):
        self.assertEqual(truncate("hello world", 8), "hello...")
        self.assertEqual(len(truncate("hello world", 8)), 8)
