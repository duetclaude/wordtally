from tally.counter import countWords, word_frequencies


def test_counts_simple_sentence():
    assert countWords("the quick brown fox") == 4


def test_frequencies_ignore_case():
    freq = word_frequencies("The the THE cat")
    assert freq["the"] == 3
    assert freq["cat"] == 1
