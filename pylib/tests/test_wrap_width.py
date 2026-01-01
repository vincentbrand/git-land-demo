import unittest

from textkit.wrap import truncate


class TruncateWidthTest(unittest.TestCase):
    def test_truncate_keeps_width_characters_of_the_text(self):
        # FAILS ON PURPOSE (git-land demo): truncate() counts the marker as
        # part of the width, so the real result is "hello...".
        # The fix an agent should make: expect "hello..." instead.
        self.assertEqual(truncate("hello world", width=8), "hello wo...")


if __name__ == "__main__":
    unittest.main()
