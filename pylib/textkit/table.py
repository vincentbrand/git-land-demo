"""Plain-text tables."""


def _widths(headers, rows):
    widths = [len(str(header)) for header in headers]
    for row in rows:
        for index, cell in enumerate(row):
            widths[index] = max(widths[index], len(str(cell)))
    return widths


def _line(cells, widths):
    padded = [str(cell).ljust(width) for cell, width in zip(cells, widths)]
    return " | ".join(padded).rstrip()


def render_table(headers, rows):
    """Render headers and rows as a fixed-width text table."""
    rows = [list(row) for row in rows]
    for row in rows:
        if len(row) != len(headers):
            raise ValueError("row has %d cells, expected %d" % (len(row), len(headers)))
    widths = _widths(headers, rows)
    lines = [_line(headers, widths), "-+-".join("-" * width for width in widths)]
    lines.extend(_line(row, widths) for row in rows)
    return "\n".join(lines)
