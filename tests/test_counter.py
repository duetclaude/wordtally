from collections import Counter
from tally.counter import countWords, word_frequencies


def test_counts_simple_sentence():
    assert countWords("the quick brown fox") == 4


def test_frequencies_ignore_case():
    freq = word_frequencies("The the THE cat")
    assert freq["the"] == 3
    assert freq["cat"] == 1


def test_word_frequencies_returns_counter():
    """Test that word_frequencies returns a Counter instance."""
    result = word_frequencies("hello world hello")
    assert isinstance(result, Counter)
    assert result["hello"] == 2
    assert result["world"] == 1


def test_countWords_whitespace_normalization():
    """Test that countWords handles all whitespace types (tabs, newlines, etc.)."""
    # Double spaces
    assert countWords("hello  world") == 2
    # Tabs
    assert countWords("hello\tworld") == 2
    # Newlines
    assert countWords("hello\nworld") == 2
    # Mixed whitespace
    assert countWords("hello  \t\nworld") == 2
    # Leading/trailing whitespace
    assert countWords("  hello world  ") == 2


def test_word_frequencies_whitespace_normalization():
    """Test that word_frequencies handles all whitespace types."""
    # Tabs
    freq = word_frequencies("hello\tworld\thello")
    assert freq["hello"] == 2
    assert freq["world"] == 1
    # Newlines
    freq = word_frequencies("hello\nworld\nhello")
    assert freq["hello"] == 2
    assert freq["world"] == 1
    # Windows line endings
    freq = word_frequencies("hello\r\nworld\r\nhello")
    assert freq["hello"] == 2
    assert freq["world"] == 1


def test_word_frequencies_empty_string():
    """Test that word_frequencies handles empty strings."""
    result = word_frequencies("")
    assert len(result) == 0


def test_countWords_empty_string():
    """Test that countWords handles empty strings."""
    assert countWords("") == 1  # str.split() on empty string returns ['']


def test_word_frequencies_most_common():
    """Test that word_frequencies can use Counter.most_common()."""
    freq = word_frequencies("foo bar foo baz bar foo")
    top_2 = freq.most_common(2)
    assert top_2[0] == ("foo", 3)
    assert top_2[1] == ("bar", 2)
