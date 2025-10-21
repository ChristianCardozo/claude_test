# Telephone Pad Number-to-Word Converter

This script takes a sequence of numbers and attempts to break it up into words using telephone pad mapping (like old phone keypads or T9 input).

## Telephone Pad Mapping

```
2: ABC
3: DEF
4: GHI
5: JKL
6: MNO
7: PQRS
8: TUV
9: WXYZ
0: (space)
```

## Usage

```bash
python3 number_to_words.py <number_sequence> [--all-combinations]
```

### Options

- `<number_sequence>`: A sequence of digits (required)
- `--all-combinations`: Show all possible letter combinations (optional)

## Examples

### Basic usage - Find word segmentations

```bash
$ python3 number_to_words.py 228
Input number sequence: 228
Phone pad mapping: {'2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl', '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz', '0': ' '}

Attempting to find valid word segmentations...
Loaded dictionary with 8 words

Found 1 valid word segmentation(s):
  1. cat
```

### Multi-word segmentation

```bash
$ python3 number_to_words.py 228364
Found 1 valid word segmentation(s):
  1. cat dog
```

### Show all possible combinations

```bash
$ python3 number_to_words.py 228 --all-combinations
All possible letter combinations:
  1. aat
  2. aau
  3. aav
  ...
  19. cat
  ...
```

## Features

- Converts number sequences to all possible letter combinations
- Attempts to find valid English word segmentations
- Uses system dictionary (`/usr/share/dict/words`) when available
- Fallback to basic word list if dictionary is not found
- Supports backtracking algorithm to find multiple valid segmentations

## How It Works

1. **Letter Mapping**: Each digit is mapped to its corresponding letters on a telephone keypad
2. **Combination Generation**: All possible letter combinations are generated using the Cartesian product
3. **Word Segmentation**: A backtracking algorithm tries different ways to segment the number sequence
4. **Dictionary Validation**: Each potential word is validated against a dictionary of valid English words
