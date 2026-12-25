"""Checks that only make sense on a macOS machine (job test-macos)."""
import os
import platform
import sys
import unittest


class MacOSOnlyTest(unittest.TestCase):
    def test_runs_on_darwin(self):
        self.assertEqual(sys.platform, "darwin")

    def test_reports_a_macos_version(self):
        self.assertNotEqual(platform.mac_ver()[0], "")

    def test_user_library_exists(self):
        self.assertTrue(os.path.isdir(os.path.expanduser("~/Library")))


if __name__ == "__main__":
    unittest.main()
