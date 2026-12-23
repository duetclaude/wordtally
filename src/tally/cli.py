import sys
from pathlib import Path
from tally.counter import countWords, word_frequencies


def main():
    """Main CLI entry point for wordtally."""
    if len(sys.argv) < 2:
        print("Usage: wordtally <file> [--top N]")
        sys.exit(1)
    
    filepath = sys.argv[1]
    top_n = None
    
    # Parse --top N option
    if len(sys.argv) > 2:
        if sys.argv[2] == "--top" and len(sys.argv) > 3:
            try:
                top_n = int(sys.argv[3])
            except ValueError:
                print(f"Error: --top argument must be an integer, got '{sys.argv[3]}'")
                sys.exit(1)
    
    # Read the file
    try:
        path = Path(filepath)
        text = path.read_text()
    except FileNotFoundError:
        print(f"Error: file '{filepath}' not found")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)
    
    # Output results
    if top_n is not None:
        # Output top N most common words
        freqs = word_frequencies(text)
        print(f"Top {top_n} words in {filepath}:")
        for i, (word, count) in enumerate(list(freqs.items())[:top_n]):
            print(f"{i+1}. {word}: {count}")
    else:
        # Output total word count
        total = countWords(text)
        print(f"Total words in {filepath}: {total}")


if __name__ == "__main__":
    main()
