import unittest

from textkit.wrap import truncate, wrap


class TruncateTest(unittest.TestCase):
    def test_short_text_is_unchanged(self):
        self.assertEqual(truncate("short"), "short")

    def test_long_text_is_cut_with_marker(self):
        self.assertEqual(truncate("the quick brown fox jumps", width=12), "the quick...")

    def test_width_smaller_than_marker_is_rejected(self):
        with self.assertRaises(ValueError):
            truncate("anything", width=2)


class WrapTest(unittest.TestCase):
    def test_wraps_on_spaces(self):
        self.assertEqual(wrap("one two three four", width=9), ["one two", "three", "four"])

    def test_long_word_gets_its_own_line(self):
        self.assertEqual(wrap("a incomprehensible b", width=5), ["a", "incomprehensible", "b"])

    def test_empty_text(self):
        self.assertEqual(wrap(""), [])


if __name__ == "__main__":
    unittest.main()
