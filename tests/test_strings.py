import unittest

from mathkit.strings import normalize_space, truncate


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class TruncateTests(unittest.TestCase):
    def test_text_shorter_than_width(self):
        self.assertEqual(truncate("hi", 5), "hi")

    def test_text_equal_to_width(self):
        self.assertEqual(truncate("hello", 5), "hello")

    def test_text_longer_than_width(self):
        self.assertEqual(truncate("abcdefgh", 6), "abc...")

    def test_width_exactly_3(self):
        self.assertEqual(truncate("hello", 3), "...")

    def test_width_less_than_3_raises(self):
        with self.assertRaises(ValueError):
            truncate("hello", 2)

    def test_width_zero_raises(self):
        with self.assertRaises(ValueError):
            truncate("hello", 0)

    def test_empty_string(self):
        self.assertEqual(truncate("", 5), "")

    def test_long_text(self):
        self.assertEqual(truncate("The quick brown fox jumps over the lazy dog", 10), "The qui...")
