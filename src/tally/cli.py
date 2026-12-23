"""Command-line entry point."""

import argparse
import sys
from pathlib import Path

from tally.counter import countWords, word_frequencies


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="wordtally", description="Count words in a file.")
    parser.add_argument("path", help="text file to count")
    parser.add_argument("--top", type=int, help="show the N most common words", metavar="N")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    text = Path(args.path).read_text(encoding="utf-8")
    
    if args.top:
        frequencies = word_frequencies(text)
        for word, count in frequencies.most_common(args.top):
            print(f"{word} {count}")
    else:
        print(countWords(text))
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
