import unittest

from mathkit.lists import window, flatten


class WindowTests(unittest.TestCase):
    def test_basic_example(self):
        self.assertEqual(window([1, 2, 3, 4], 3), [(1, 2, 3), (2, 3, 4)])

    def test_window_size_one(self):
        self.assertEqual(window([1, 2, 3], 1), [(1,), (2,), (3,)])

    def test_window_size_equals_length(self):
        self.assertEqual(window([1, 2, 3], 3), [(1, 2, 3)])

    def test_window_size_greater_than_length(self):
        self.assertEqual(window([1, 2, 3], 5), [])

    def test_empty_list(self):
        self.assertEqual(window([], 1), [])

    def test_single_element(self):
        self.assertEqual(window([1], 1), [(1,)])

    def test_size_zero_raises_error(self):
        with self.assertRaises(ValueError):
            window([1, 2, 3], 0)

    def test_negative_size_raises_error(self):
        with self.assertRaises(ValueError):
            window([1, 2, 3], -1)

    def test_with_strings(self):
        self.assertEqual(window("abcd", 2), [("a", "b"), ("b", "c"), ("c", "d")])


class FlattenTests(unittest.TestCase):
    def test_basic_flatten(self):
        self.assertEqual(flatten([[1, 2], [3, 4]]), [1, 2, 3, 4])

    def test_mixed_iterables(self):
        self.assertEqual(flatten([[1, 2], (3, 4), [5]]), [1, 2, 3, 4, 5])

    def test_strings_treated_as_atomic(self):
        self.assertEqual(flatten([["a", "b"], ["c", "d"]]), ["a", "b", "c", "d"])

    def test_nested_strings_not_expanded(self):
        self.assertEqual(flatten(["hello", "world"]), ["hello", "world"])

    def test_empty_nested_list(self):
        self.assertEqual(flatten([]), [])

    def test_empty_sublists(self):
        self.assertEqual(flatten([[], [1, 2], []]), [1, 2])

    def test_single_sublist(self):
        self.assertEqual(flatten([[1, 2, 3]]), [1, 2, 3])

    def test_single_element_sublists(self):
        self.assertEqual(flatten([[1], [2], [3]]), [1, 2, 3])

    def test_mixed_iterables_and_scalars(self):
        self.assertEqual(flatten([[1, 2], 3, [4, 5]]), [1, 2, 3, 4, 5])
