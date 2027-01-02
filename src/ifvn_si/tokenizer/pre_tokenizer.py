"""
###############################################
# Program: pre_tokenizer.py                   #
# Author: Quoc Bao Nguyen                     #
# Date created: JAN 1 2027                    #
# Last modified date: JAN 1 2027              #
# Last modified by: Quoc Bao Nguyen           #
###############################################
"""

import regex

GPT4_PATTERN = (
    r"'(?i:[sdmt]|ll|ve|re)"
    r"|[^\r\n\p{L}\p{N}]?+\p{L}++"
    r"|\p{N}{1,3}+"
    r"| ?[^\s\p{L}\p{N}]++[\r\n]*+"
    r"|\s++$"
    r"|\s*[\r\n]"
    r"|\s+(?!\S)"
    r"|\s"
)

def validate_coverage(text: str, pattern: str) -> bool:
    previous_end = 0

    for match in regex.finditer(pattern, text):
        start = match.start()
        end = match.end()

        if start != previous_end:
            return False

        previous_end = end

    if previous_end != len(text):
        return False

    return True 

def pre_tokenize(text: str) -> list[str]:
    tokens = []
    previous_end = 0

    for match in regex.finditer(GPT4_PATTERN, text):
        start = match.start()
        end = match.end()

        if start != previous_end:
            raise ValueError(
                f"Pre-tokenization failed: expected match at position "
                f"{previous_end}, but found match at position {start}."
            )

        tokens.append(match.group())
        previous_end = end

    if previous_end != len(text):
        raise ValueError(
            f"Pre-tokenization failed: text coverage ended at position "
            f"{previous_end}, expected {len(text)}."
        )

    return tokens

def main():
    #print(validate_coverage("Hello world!", r"[A-Za-z]+|\s+|[.!]"))
    #print(validate_coverage("Hello 😀!", r"[A-Za-z]+|\s+|[.!]"))
    #print(validate_coverage("Hello 😀!", r"(?s)[A-Za-z]+|\s+|[.!]|."))
    #print(validate_coverage("", r"[A-Za-z]+"))
    return 0

"""
if __name__ == "__main__":
    main()
"""