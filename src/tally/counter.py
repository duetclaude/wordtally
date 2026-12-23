def countWords(text):
    """Count words in the given text.
    
    Args:
        text: A string containing words separated by whitespace.
        
    Returns:
        The total number of words in the text.
    """
    return len(text.split())


def word_frequencies(text):
    """Return a dictionary of word frequencies in the given text.
    
    Args:
        text: A string containing words separated by whitespace.
        
    Returns:
        A dictionary mapping words to their frequencies, sorted by frequency (descending).
    """
    words = text.split()
    frequencies = {}
    for word in words:
        # Normalize to lowercase for consistent counting
        word_lower = word.lower()
        frequencies[word_lower] = frequencies.get(word_lower, 0) + 1
    
    # Return sorted by frequency (descending), then alphabetically
    return dict(sorted(frequencies.items(), key=lambda x: (-x[1], x[0])))
