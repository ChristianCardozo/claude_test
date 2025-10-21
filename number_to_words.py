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


def load_dictionary(dict_file: str = '/usr/share/dict/words') -> Set[str]:
    """Load a dictionary of valid English words."""
    try:
        with open(dict_file, 'r') as f:
            words = set(word.strip().lower() for word in f)
        return words
    except FileNotFoundError:
        # Return a basic set if dictionary file not found
        return set(['hello', 'world', 'the', 'test', 'good', 'bad', 'cat', 'dog'])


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
    if len(sys.argv) < 2:
        print("Usage: python number_to_words.py <number_sequence> [--all-combinations]")
        print("\nExample: python number_to_words.py 4355")
        print("         python number_to_words.py 43556 --all-combinations")
        sys.exit(1)

    number_sequence = sys.argv[1]
    show_all_combinations = '--all-combinations' in sys.argv

    # Validate input
    if not all(c.isdigit() for c in number_sequence):
        print("Error: Input must contain only digits")
        sys.exit(1)

    print(f"Input number sequence: {number_sequence}")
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
    dictionary = load_dictionary()
    print(f"Loaded dictionary with {len(dictionary)} words")
    print()

    segmentations = find_word_segmentations(number_sequence, dictionary, max_results=20)

    if segmentations:
        print(f"Found {len(segmentations)} valid word segmentation(s):")
        for i, seg in enumerate(segmentations, 1):
            print(f"  {i}. {' '.join(seg)}")
    else:
        print("No valid word segmentations found.")
        print("\nTrying to show some possible combinations:")
        combinations = number_to_letters(number_sequence)
        print(f"  Sample combinations: {', '.join(combinations[:10])}")


if __name__ == '__main__':
    main()
