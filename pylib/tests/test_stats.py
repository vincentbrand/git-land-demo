import unittest

from textkit.stats import average_word_length, longest_word, word_count


class StatsTest(unittest.TestCase):
    def test_word_count(self):
        self.assertEqual(word_count("one two  three"), 3)

    def test_word_count_of_empty_text(self):
        self.assertEqual(word_count(""), 0)

    def test_longest_word_prefers_the_first(self):
        self.assertEqual(longest_word("aa bbb ccc d"), "bbb")

    def test_longest_word_of_empty_text(self):
        self.assertEqual(longest_word(""), "")

    def test_average_word_length(self):
        self.assertEqual(average_word_length("ab abcd"), 3.0)

    def test_average_word_length_of_empty_text(self):
        self.assertEqual(average_word_length(""), 0.0)


if __name__ == "__main__":
    unittest.main()
