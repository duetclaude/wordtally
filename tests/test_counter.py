import pytest
from tally.counter import countWords, word_frequencies


class TestCountWords:
    """Tests for the countWords function."""
    
    def test_empty_string(self):
        """Empty string should return 0 words."""
        assert countWords("") == 0
    
    def test_single_word(self):
        """Single word should return 1."""
        assert countWords("hello") == 1
    
    def test_multiple_words(self):
        """Multiple words separated by single space."""
        assert countWords("hello world foo") == 3
    
    @pytest.mark.parametrize("text,expected", [
        ("hello  world", 2),  # double space
        ("hello   world", 2),  # triple space
        ("  hello world  ", 2),  # leading and trailing spaces
        ("hello\tworld", 2),  # tab separator
        ("hello\nworld", 2),  # newline separator
        ("hello\r\nworld", 2),  # Windows newline
        ("  hello  \n  world  ", 2),  # mixed whitespace
        ("   ", 0),  # only whitespace
        ("\t\n  \r\n", 0),  # only various whitespace
    ])
    def test_whitespace_edge_cases(self, text, expected):
        """Test that whitespace is normalized correctly."""
        assert countWords(text) == expected


class TestWordFrequencies:
    """Tests for the word_frequencies function."""
    
    def test_empty_string(self):
        """Empty string should return empty dict."""
        assert word_frequencies("") == {}
    
    def test_single_word(self):
        """Single word appears once."""
        result = word_frequencies("hello")
        assert result == {"hello": 1}
    
    def test_multiple_words_unique(self):
        """Multiple unique words each appear once."""
        result = word_frequencies("hello world foo")
        assert result == {"foo": 1, "hello": 1, "world": 1}  # alphabetically sorted
    
    def test_repeated_words(self):
        """Repeated words are counted correctly."""
        result = word_frequencies("hello world hello")
        assert result["hello"] == 2
        assert result["world"] == 1
    
    def test_case_insensitive(self):
        """Frequencies should be case-insensitive."""
        result = word_frequencies("Hello hello HELLO")
        assert result["hello"] == 3
    
    def test_sorted_by_frequency(self):
        """Results should be sorted by frequency (descending)."""
        result = word_frequencies("a a a b b c")
        items = list(result.items())
        # 'a' has 3, 'b' has 2, 'c' has 1
        assert items[0] == ("a", 3)
        assert items[1] == ("b", 2)
        assert items[2] == ("c", 1)
    
    @pytest.mark.parametrize("text", [
        "hello  world",  # double space
        "hello   world",  # triple space
        "  hello world  ",  # leading and trailing spaces
        "hello\tworld",  # tab separator
        "hello\nworld",  # newline separator
        "hello\r\nworld",  # Windows newline
        "  hello  \n  world  ",  # mixed whitespace
    ])
    def test_whitespace_edge_cases(self, text):
        """Whitespace should not affect word counting or frequency."""
        result = word_frequencies(text)
        assert result["hello"] == 1
        assert result["world"] == 1
        assert len(result) == 2
