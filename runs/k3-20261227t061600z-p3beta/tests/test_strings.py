import unittest

from mathkit.strings import normalize_space, truncate


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class TruncateTests(unittest.TestCase):
    def test_no_truncation_when_fits(self):
        self.assertEqual(truncate("abc", 5), "abc")
        self.assertEqual(truncate("hello", 5), "hello")

    def test_truncates_when_too_long(self):
        self.assertEqual(truncate("abcdefgh", 6), "abc...")
        self.assertEqual(truncate("hello world", 8), "hello...")

    def test_exact_width(self):
        self.assertEqual(len(truncate("abcdefgh", 6)), 6)
        self.assertEqual(len(truncate("hello world", 8)), 8)

    def test_minimum_width(self):
        self.assertEqual(truncate("abcdef", 3), "...")

    def test_width_too_small_raises(self):
        with self.assertRaises(ValueError):
            truncate("hello", 2)
        with self.assertRaises(ValueError):
            truncate("hello", 1)
        with self.assertRaises(ValueError):
            truncate("hello", 0)

    def test_edge_case_one_char_over_width(self):
        self.assertEqual(truncate("abcd", 3), "...")
