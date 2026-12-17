import unittest

from app.version import bump


class TestBump(unittest.TestCase):
    def test_minor_resets_patch(self):
        self.assertEqual(bump("1.4.2", "minor"), "1.5.0")

    def test_unknown_part(self):
        with self.assertRaises(ValueError):
            bump("1.0.0", "x")
