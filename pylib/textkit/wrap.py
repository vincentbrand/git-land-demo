"""Shortening and wrapping text."""


def truncate(text, width=20, marker="..."):
    """Cut text to at most width characters, ending in marker when it was cut."""
    if width < len(marker):
        raise ValueError("width must be at least %d" % len(marker))
    if len(text) <= width:
        return text
    return text[: width - len(marker)].rstrip() + marker


def wrap(text, width=40):
    """Break text into lines of at most width characters, on spaces."""
    lines = []
    current = ""
    for word in text.split():
        candidate = word if not current else current + " " + word
        if len(candidate) <= width or not current:
            current = candidate
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines
