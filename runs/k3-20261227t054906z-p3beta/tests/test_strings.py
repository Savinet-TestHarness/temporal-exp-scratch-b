import unittest

from mathkit.strings import normalize_space, truncate


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class TruncateTests(unittest.TestCase):
    def test_basic_truncation(self):
        self.assertEqual(truncate("abcdefgh", 6), "abc...")

    def test_text_fits(self):
        self.assertEqual(truncate("hi", 6), "hi")

    def test_text_equals_width(self):
        self.assertEqual(truncate("hello", 5), "hello")

    def test_exact_truncation(self):
        self.assertEqual(truncate("abcdefgh", 5), "ab...")
        self.assertEqual(len(truncate("abcdefgh", 5)), 5)

    def test_minimum_width(self):
        self.assertEqual(truncate("abcd", 3), "...")
        self.assertEqual(len(truncate("abcd", 3)), 3)

    def test_raises_for_width_less_than_3(self):
        with self.assertRaises(ValueError):
            truncate("hello", 2)
        with self.assertRaises(ValueError):
            truncate("hello", 1)
        with self.assertRaises(ValueError):
            truncate("hello", 0)

    def test_long_text_truncation(self):
        long_text = "a" * 100
        result = truncate(long_text, 10)
        self.assertEqual(result, "a" * 7 + "...")
        self.assertEqual(len(result), 10)

    def test_empty_string(self):
        self.assertEqual(truncate("", 5), "")

    def test_single_character(self):
        self.assertEqual(truncate("x", 10), "x")
