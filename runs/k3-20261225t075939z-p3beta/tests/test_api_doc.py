"""Full-suite-only check: every public function in mathkit/numbers.py is documented in API.md."""
import inspect
import pathlib
import unittest

import mathkit.numbers as numbers

ROOT = pathlib.Path(__file__).resolve().parent.parent


class ApiDocTests(unittest.TestCase):
    def test_numbers_functions_documented(self):
        doc = (ROOT / "API.md").read_text()
        public = [n for n, f in inspect.getmembers(numbers, inspect.isfunction)
                  if not n.startswith("_") and f.__module__ == numbers.__name__]
        missing = [n for n in public if f"`{n}(" not in doc]
        self.assertEqual(missing, [], f"undocumented in API.md: {missing}")
