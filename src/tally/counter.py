"""Word counting helpers."""

from collections import Counter


def countWords(text: str) -> int:
    """Return the number of words in ``text``."""
    return len(text.split(" "))


def word_frequencies(text: str) -> Counter[str]:
    """Return how often each word appears, case-insensitively."""
    return Counter(word.lower() for word in text.split())
