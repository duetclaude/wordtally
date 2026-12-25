from tally.counter import countWords, word_frequencies


def test_counts_simple_sentence():
    assert countWords("the quick brown fox") == 4


def test_frequencies_ignore_case():
    freq = word_frequencies("The the THE cat")
    assert freq["the"] == 3
    assert freq["cat"] == 1


def test_countWords_double_spaces():
    """Test that multiple consecutive spaces are handled correctly."""
    assert countWords("hello  world") == 2
    assert countWords("one   two   three") == 3


def test_countWords_leading_trailing_whitespace():
    """Test that leading and trailing whitespace is stripped."""
    assert countWords("  hello world  ") == 2
    assert countWords("\t hello world \t") == 2


def test_countWords_tabs():
    """Test that tabs are handled as whitespace separators."""
    assert countWords("hello\tworld") == 2
    assert countWords("one\t\ttwo\t\tthree") == 3


def test_countWords_mixed_newlines():
    """Test that newlines are handled as whitespace separators."""
    assert countWords("hello\nworld") == 2
    assert countWords("hello\r\nworld") == 2
    assert countWords("one\ntwo\r\nthree") == 3


def test_countWords_empty_and_whitespace_only():
    """Test that empty strings and whitespace-only strings return 0."""
    assert countWords("") == 0
    assert countWords("   ") == 0
    assert countWords("\t\n  \r\n") == 0


def test_countWords_mixed_whitespace():
    """Test complex input with mixed whitespace types."""
    assert countWords("  hello\t world  \n  foo\r\nbar  ") == 4
