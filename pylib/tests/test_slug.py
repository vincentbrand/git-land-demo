import unittest

from textkit.slug import slugify


class SlugifyTest(unittest.TestCase):
    def test_default_separator(self):
        self.assertEqual(slugify("Hello, World!"), "hello_world")

    def test_collapses_punctuation_and_spaces(self):
        self.assertEqual(slugify("  a --- b  ", separator="+"), "a+b")

    def test_custom_separator(self):
        self.assertEqual(slugify("Release Notes 2026", separator="."), "release.notes.2026")

    def test_empty_text(self):
        self.assertEqual(slugify(""), "")


if __name__ == "__main__":
    unittest.main()
