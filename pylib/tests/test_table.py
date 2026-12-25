import unittest

from textkit.table import render_table


class RenderTableTest(unittest.TestCase):
    def test_columns_are_padded_to_the_widest_cell(self):
        table = render_table(["name", "qty"], [["apple", 3], ["fig", 12]])
        self.assertEqual(
            table.split("\n"),
            [
                "name  | qty",
                "------+----",
                "apple | 3",
                "fig   | 12",
            ],
        )

    def test_no_rows_gives_header_and_rule(self):
        self.assertEqual(render_table(["a", "bb"], []), "a | bb\n--+---")

    def test_row_of_wrong_length_is_rejected(self):
        with self.assertRaises(ValueError):
            render_table(["a", "b"], [["only one"]])

    def test_right_alignment(self):
        table = render_table(["name", "qty"], [["apple", 3], ["fig", 12]], align=["left", "right"])
        self.assertEqual(
            table.split("\n"),
            [
                "name  | qty",
                "------+----",
                "apple |   3",
                "fig   |  12",
            ],
        )

    def test_bad_alignment_is_rejected(self):
        with self.assertRaises(ValueError):
            render_table(["a"], [], align=["center"])
        with self.assertRaises(ValueError):
            render_table(["a", "b"], [], align=["left"])


if __name__ == "__main__":
    unittest.main()
