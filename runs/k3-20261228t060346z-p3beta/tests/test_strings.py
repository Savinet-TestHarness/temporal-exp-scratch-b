import unittest

from mathkit.strings import normalize_space, slugify


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class SlugifyTests(unittest.TestCase):
    def test_basic_example(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_symbols_example(self):
        self.assertEqual(slugify("C# & .NET"), "c-net")

    def test_lowercase(self):
        self.assertEqual(slugify("UPPERCASE"), "uppercase")

    def test_numbers(self):
        self.assertEqual(slugify("Test 123"), "test-123")

    def test_multiple_dashes(self):
        self.assertEqual(slugify("hello---world"), "hello-world")

    def test_leading_trailing_dashes(self):
        self.assertEqual(slugify("---hello-world---"), "hello-world")

    def test_special_characters(self):
        self.assertEqual(slugify("hello@world#test"), "hello-world-test")

    def test_empty_string(self):
        self.assertEqual(slugify(""), "")

    def test_only_special_chars(self):
        self.assertEqual(slugify("@#$%^&*"), "")

    def test_spaces_converted_to_dashes(self):
        self.assertEqual(slugify("hello world test"), "hello-world-test")
