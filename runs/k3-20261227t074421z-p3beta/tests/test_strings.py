import unittest

from mathkit.strings import normalize_space, truncate


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class TruncateTests(unittest.TestCase):
    def test_no_truncation_needed(self):
        self.assertEqual(truncate("abc", 5), "abc")

    def test_exact_width(self):
        self.assertEqual(truncate("abcde", 5), "abcde")

    def test_truncation_basic(self):
        self.assertEqual(truncate("abcdefgh", 6), "abc...")

    def test_truncation_longer(self):
        self.assertEqual(truncate("abcdefghijklmnop", 10), "abcdefg...")

    def test_width_3(self):
        self.assertEqual(truncate("abcdef", 3), "...")

    def test_width_less_than_3_raises(self):
        with self.assertRaises(ValueError):
            truncate("abc", 2)

    def test_width_1_raises(self):
        with self.assertRaises(ValueError):
            truncate("abc", 1)

    def test_empty_string(self):
        self.assertEqual(truncate("", 5), "")

    def test_single_char_no_truncation(self):
        self.assertEqual(truncate("a", 5), "a")
