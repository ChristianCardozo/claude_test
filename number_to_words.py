#!/usr/bin/env python3
"""
Telephone Pad Number-to-Word Converter

This script takes a sequence of numbers and attempts to break it up into words
using telephone pad mapping (like old phone keypads or T9 input).

Telephone pad mapping:
2: ABC
3: DEF
4: GHI
5: JKL
6: MNO
7: PQRS
8: TUV
9: WXYZ
0: (space)
"""

import sys
from typing import List, Set
from itertools import product


# Telephone pad mapping
PHONE_MAPPING = {
    '2': 'abc',
    '3': 'def',
    '4': 'ghi',
    '5': 'jkl',
    '6': 'mno',
    '7': 'pqrs',
    '8': 'tuv',
    '9': 'wxyz',
    '0': ' ',
}


def load_dictionary(dict_file: str = '/usr/share/dict/words', min_length: int = 2, debug: bool = False) -> Set[str]:
    """Load a dictionary of valid English words."""
    try:
        with open(dict_file, 'r') as f:
            # Filter: only alphabetic words, minimum length, lowercase
            words = set()
            for word in f:
                word = word.strip().lower()
                # Only include words that are purely alphabetic and meet minimum length
                if word.isalpha() and len(word) >= min_length:
                    words.add(word)

            if debug:
                print(f"[DEBUG] Loaded {len(words)} words from {dict_file}")
                # Show some sample words that could match "228"
                sample = [w for w in sorted(words) if len(w) == 3][:20]
                print(f"[DEBUG] Sample 3-letter words: {', '.join(sample)}")

            return words
    except FileNotFoundError:
        if debug:
            print(f"[DEBUG] Dictionary file {dict_file} not found, using fallback")
        # Return a basic set if dictionary file not found
        fallback = set(['hello', 'world', 'the', 'test', 'good', 'bad', 'cat', 'dog', 'a', 'i', 'be', 'to', 'in', 'it', 'of', 'on', 'at', 'bat'])
        # Filter by minimum length
        return set(w for w in fallback if len(w) >= min_length)


def number_to_letters(number: str) -> List[str]:
    """
    Convert a number sequence to all possible letter combinations.

    Args:
        number: String of digits (e.g., "23")

    Returns:
        List of all possible letter combinations
    """
    if not number:
        return ['']

    # Filter valid digits
    valid_digits = [d for d in number if d in PHONE_MAPPING]

    if not valid_digits:
        return ['']

    # Get letter options for each digit
    letter_options = [PHONE_MAPPING[d] for d in valid_digits]

    # Generate all combinations
    combinations = [''.join(combo) for combo in product(*letter_options)]

    return combinations


def find_word_segmentations(number: str, dictionary: Set[str], max_results: int = 10) -> List[List[str]]:
    """
    Find valid word segmentations of a number sequence.

    Args:
        number: String of digits
        dictionary: Set of valid words
        max_results: Maximum number of results to return

    Returns:
        List of valid word segmentations (each segmentation is a list of words)
    """
    results = []

    def backtrack(start: int, current_segmentation: List[str]):
        """Recursively find valid segmentations."""
        if len(results) >= max_results:
            return

        if start == len(number):
            results.append(current_segmentation[:])
            return

        # Try different segment lengths
        for end in range(start + 1, len(number) + 1):
            segment = number[start:end]
            possible_words = number_to_letters(segment)

            # Check if any combination forms a valid word
            for word in possible_words:
                if word.lower() in dictionary:
                    current_segmentation.append(word)
                    backtrack(end, current_segmentation)
                    current_segmentation.pop()

    backtrack(0, [])
    return results


def main():
    """Main function to run the converter."""
    if len(sys.argv) < 2 or '--help' in sys.argv:
        print("Usage: python number_to_words.py <number_sequence> [options]")
        print("\nOptions:")
        print("  --all-combinations    Show all possible letter combinations")
        print("  --debug               Show debug information")
        print("  --min-length N        Minimum word length (default: 2)")
        print("  --max-results N       Maximum results to show (default: 20)")
        print("\nExample: python number_to_words.py 228")
        print("         python number_to_words.py 228 --debug")
        print("         python number_to_words.py 2284663 --min-length 3")
        sys.exit(1)

    number_sequence = sys.argv[1]
    show_all_combinations = '--all-combinations' in sys.argv
    debug = '--debug' in sys.argv

    # Parse min-length option
    min_length = 2
    if '--min-length' in sys.argv:
        try:
            idx = sys.argv.index('--min-length')
            min_length = int(sys.argv[idx + 1])
        except (IndexError, ValueError):
            print("Error: --min-length requires a number")
            sys.exit(1)

    # Parse max-results option
    max_results = 20
    if '--max-results' in sys.argv:
        try:
            idx = sys.argv.index('--max-results')
            max_results = int(sys.argv[idx + 1])
        except (IndexError, ValueError):
            print("Error: --max-results requires a number")
            sys.exit(1)

    # Validate input
    if not all(c.isdigit() for c in number_sequence):
        print("Error: Input must contain only digits")
        sys.exit(1)

    print(f"Input number sequence: {number_sequence}")
    if debug:
        print(f"Phone pad mapping: {PHONE_MAPPING}")
    print()

    # Show all possible letter combinations
    if show_all_combinations:
        print("All possible letter combinations:")
        combinations = number_to_letters(number_sequence)
        if len(combinations) <= 100:
            for i, combo in enumerate(combinations, 1):
                print(f"  {i}. {combo}")
        else:
            print(f"  Total combinations: {len(combinations)} (too many to display)")
            print(f"  First 20: {', '.join(combinations[:20])}")
        print()

    # Try to find valid word segmentations
    print("Attempting to find valid word segmentations...")
    dictionary = load_dictionary(min_length=min_length, debug=debug)
    print(f"Loaded dictionary with {len(dictionary)} words (min length: {min_length})")
    print()

    segmentations = find_word_segmentations(number_sequence, dictionary, max_results=max_results)

    if segmentations:
        print(f"Found {len(segmentations)} valid word segmentation(s):")
        for i, seg in enumerate(segmentations, 1):
            print(f"  {i}. {' '.join(seg)}")
    else:
        print("No valid word segmentations found.")
        print("\nPossible reasons:")
        print("  - The number sequence doesn't form any valid words")
        print("  - Try using --min-length 1 to allow single letters")
        print("  - Try using --debug to see what's in the dictionary")
        print("\nSome possible combinations:")
        combinations = number_to_letters(number_sequence)
        print(f"  Sample combinations: {', '.join(combinations[:10])}")


if __name__ == '__main__':
    main()
