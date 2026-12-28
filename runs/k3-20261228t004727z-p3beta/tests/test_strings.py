import unittest

from mathkit.strings import normalize_space, slugify


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class SlugifyTests(unittest.TestCase):
    def test_hello_world(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_csharp_net(self):
        self.assertEqual(slugify("C# & .NET"), "c-net")

    def test_already_lowercase(self):
        self.assertEqual(slugify("hello-world"), "hello-world")

    def test_spaces(self):
        self.assertEqual(slugify("hello world"), "hello-world")

    def test_multiple_hyphens(self):
        self.assertEqual(slugify("hello---world"), "hello-world")

    def test_leading_trailing_hyphens(self):
        self.assertEqual(slugify("-hello-world-"), "hello-world")

    def test_special_chars(self):
        self.assertEqual(slugify("hello@#$world"), "hello-world")

    def test_numbers(self):
        self.assertEqual(slugify("hello 123 world"), "hello-123-world")

    def test_only_special_chars(self):
        self.assertEqual(slugify("@#$%^&*"), "")

    def test_empty_string(self):
        self.assertEqual(slugify(""), "")
