"""
###############################################
# Program: compare_cl100k.py                  #
# Author: Quoc Bao Nguyen                     #
# Date created: JAN 1 2027                    #
# Last modified date: JAN 1 2027              #
# Last modified by: Quoc Bao Nguyen           #
###############################################
"""

import regex
import tiktoken

from ifvn_si.tokenizer.pre_tokenizer import (
    GPT4_PATTERN,
    pre_tokenize,
)

# Load OpenAI's reference encoding.
encoding = tiktoken.get_encoding("cl100k_base")

# Retrieve its pre-tokenization pattern.
reference_pattern = encoding._pat_str
assert GPT4_PATTERN == reference_pattern

print("Patterns identical:", GPT4_PATTERN == reference_pattern)

print("Our pattern length:", len(GPT4_PATTERN))
print("Reference pattern length:", len(reference_pattern))

if GPT4_PATTERN != reference_pattern:
    print("\nOur pattern:", repr(GPT4_PATTERN))
    print("\nReference pattern:", repr(reference_pattern))

    for i in range(min(len(GPT4_PATTERN), len(reference_pattern))):
        if GPT4_PATTERN[i] != reference_pattern[i]:
            print("\nFirst difference at position:", i)
            print("Our character:", repr(GPT4_PATTERN[i]))
            print("Reference character:", repr(reference_pattern[i]))
            break

    raise AssertionError("GPT4_PATTERN differs from cl100k_base.")

# Check whether our pattern matches the reference.
print("Patterns identical:", GPT4_PATTERN == reference_pattern)

test_cases = [
    # Contractions
    "I'm learning.",
    "you're ready",
    "they've arrived",
    "I'd agree",

    # Whitespace
    "Multiple    spaces",
    "Trailing spaces   ",
    "\tTabbed text",
    " \t  Mixed whitespace",

    # Newlines
    "Line one\nLine two",
    "Line one\r\nLine two",
    "Multiple\n\nNewlines",

    # Numbers
    "123456789",
    "Version 3.14",
    "1234567890",

    # Punctuation
    "Hello!!!",
    "What?! Really...",
    "$100 + $200 = $300",

    # Unicode
    "Xin chào Việt Nam!",
    "你好世界",
    "こんにちは",
    "Hello 😀!",
    "👨‍💻🚀",
    "café",
    "e\u0301",
]

for text in test_cases:
    our_tokens = pre_tokenize(text)
    reference_tokens = regex.findall(reference_pattern, text)

    # Verify segmentation matches the reference.
    assert our_tokens == reference_tokens, (
        f"Segmentation mismatch for input: {text!r}"
    )

    # Verify that no characters are lost or modified.
    assert "".join(our_tokens) == text, (
        f"Lossless reconstruction failed for input: {text!r}"
    )

    print("\nInput:", repr(text))
    print("IFVN-SI:", our_tokens)
    print("Reference:", reference_tokens)
    print("Identical:", our_tokens == reference_tokens)

print("\nAll comparison tests passed!")