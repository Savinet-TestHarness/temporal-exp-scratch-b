import unittest

from mathkit.lists import flatten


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
