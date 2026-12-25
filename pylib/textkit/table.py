"""Plain-text tables."""

ALIGNMENTS = ("left", "right")


def _widths(headers, rows):
    widths = [len(str(header)) for header in headers]
    for row in rows:
        for index, cell in enumerate(row):
            widths[index] = max(widths[index], len(str(cell)))
    return widths


def _pad(cell, width, align):
    text = str(cell)
    return text.rjust(width) if align == "right" else text.ljust(width)


def _line(cells, widths, aligns):
    padded = [_pad(cell, width, align) for cell, width, align in zip(cells, widths, aligns)]
    return " | ".join(padded).rstrip()


def _checked(headers, rows, align):
    rows = [list(row) for row in rows]
    for row in rows:
        if len(row) != len(headers):
            raise ValueError("row has %d cells, expected %d" % (len(row), len(headers)))
    aligns = list(align) if align is not None else ["left"] * len(headers)
    if len(aligns) != len(headers):
        raise ValueError("align has %d entries, expected %d" % (len(aligns), len(headers)))
    for entry in aligns:
        if entry not in ALIGNMENTS:
            raise ValueError("unknown alignment: %r" % (entry,))
    return rows, aligns


def render_table(headers, rows, align=None):
    """Render headers and rows as a fixed-width text table.

    align is an optional list with "left" or "right" per column.
    """
    rows, aligns = _checked(headers, rows, align)
    widths = _widths(headers, rows)
    lines = [_line(headers, widths, aligns), "-+-".join("-" * width for width in widths)]
    lines.extend(_line(row, widths, aligns) for row in rows)
    return "\n".join(lines)


def render_markdown(headers, rows, align=None):
    """Render headers and rows as a GitHub-flavoured Markdown table."""
    rows, aligns = _checked(headers, rows, align)
    rule = ["---:" if entry == "right" else "---" for entry in aligns]
    lines = [headers, rule] + rows
    return "\n".join("| " + " | ".join(_escape(cell) for cell in line) + " |" for line in lines)


def _escape(cell):
    return str(cell).replace("|", "\\|")
