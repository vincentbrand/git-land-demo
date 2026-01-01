"""Simple statistics about a piece of text."""


def words(text):
    """Return the whitespace-separated words of text."""
    return text.split()


def word_count(text):
    """Return how many words text has."""
    return len(words(text))


def longest_word(text):
    """Return the first longest word of text, or an empty string."""
    best = ""
    for word in words(text):
        if len(word) > len(best):
            best = word
    return best
