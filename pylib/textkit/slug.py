"""URL-friendly slugs."""
import re

_NOT_ALNUM = re.compile(r"[^a-z0-9]+")


def slugify(text, separator="_"):
    """Lower-case text and join its words with separator."""
    words = _NOT_ALNUM.sub(" ", text.lower()).split()
    return separator.join(words)
