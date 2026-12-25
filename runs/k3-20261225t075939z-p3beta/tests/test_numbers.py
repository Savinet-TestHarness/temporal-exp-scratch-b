import unittest

from mathkit.numbers import mean, variance


class MeanTests(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean([1, 2, 3]), 2)

    def test_empty(self):
        with self.assertRaises(ValueError):
            mean([])


class VarianceTests(unittest.TestCase):
    def test_variance(self):
        self.assertEqual(variance([1, 2, 3, 4]), 1.25)

    def test_variance_single(self):
        self.assertEqual(variance([5]), 0)

    def test_variance_identical(self):
        self.assertEqual(variance([3, 3, 3]), 0)

    def test_variance_empty(self):
        with self.assertRaises(ValueError):
            variance([])
