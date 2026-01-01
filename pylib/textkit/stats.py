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


def average_word_length(text):
    """Return the mean word length of text, or 0.0 for empty text."""
    found = words(text)
    if not found:
        return 0.0
    return sum(len(word) for word in found) / len(found)
