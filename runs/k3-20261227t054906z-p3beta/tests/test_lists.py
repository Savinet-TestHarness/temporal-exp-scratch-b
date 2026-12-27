import unittest

from mathkit.lists import window


class WindowTests(unittest.TestCase):
    def test_basic_window(self):
        self.assertEqual(window([1, 2, 3, 4], 3), [(1, 2, 3), (2, 3, 4)])

    def test_window_size_one(self):
        self.assertEqual(window([1, 2, 3], 1), [(1,), (2,), (3,)])

    def test_window_size_equals_length(self):
        self.assertEqual(window([1, 2, 3], 3), [(1, 2, 3)])

    def test_window_size_greater_than_length(self):
        self.assertEqual(window([1, 2, 3], 5), [])

    def test_window_empty_list(self):
        self.assertEqual(window([], 1), [])

    def test_window_size_zero(self):
        with self.assertRaises(ValueError):
            window([1, 2, 3], 0)

    def test_window_negative_size(self):
        with self.assertRaises(ValueError):
            window([1, 2, 3], -1)

    def test_window_with_strings(self):
        self.assertEqual(window("abcd", 2), [("a", "b"), ("b", "c"), ("c", "d")])

    def test_window_single_element(self):
        self.assertEqual(window([42], 1), [(42,)])
