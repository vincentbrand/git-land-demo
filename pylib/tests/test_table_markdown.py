import unittest

from textkit.table import render_markdown


class RenderMarkdownTest(unittest.TestCase):
    def test_basic_table(self):
        table = render_markdown(["name", "qty"], [["apple", 3]])
        self.assertEqual(
            table.split("\n"),
            [
                "| name | qty |",
                "| --- | --- |",
                "| apple | 3 |",
            ],
        )

    def test_right_aligned_column(self):
        table = render_markdown(["name", "qty"], [], align=["left", "right"])
        self.assertEqual(table.split("\n")[1], "| --- | ---: |")

    def test_pipes_in_cells_are_escaped(self):
        table = render_markdown(["expr"], [["a | b"]])
        self.assertEqual(table.split("\n")[2], "| a \\| b |")

    def test_row_of_wrong_length_is_rejected(self):
        with self.assertRaises(ValueError):
            render_markdown(["a", "b"], [["only one"]])


if __name__ == "__main__":
    unittest.main()
