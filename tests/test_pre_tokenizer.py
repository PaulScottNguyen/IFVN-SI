"""
###############################################
# Program: test_pre_tokenizer.py              #
# Author: Quoc Bao Nguyen                     #
# Date created: JAN 1 2027                    #
# Last modified date: JAN 1 2027              #
# Last modified by: Quoc Bao Nguyen           #
###############################################
"""
import pytest
import regex

from ifvn_si.tokenizer.pre_tokenizer import validate_coverage
from ifvn_si.tokenizer.pre_tokenizer import pre_tokenize

class TestPreTokenizer:

    def test_complete_coverage(self):
        text = "Hello world!"
        pattern = r"[A-Za-z]+|\s+|[.!]"

        assert validate_coverage(text, pattern) is True

    def test_missing_characters(self):
        text = "Hello 😀!"
        pattern = r"[A-Za-z]+|\s+|[.!]"

        assert validate_coverage(text, pattern) is False

    def test_empty_input(self):
        text = ""
        pattern = r"[A-Za-z]+"

        assert validate_coverage(text, pattern) is True

    def test_newline_coverage(self):
        text = "Hello\nworld!"
        pattern = r"[A-Za-z]+|\s+|[.!]"

        assert validate_coverage(text, pattern) is True

    def test_unicode_fallback(self):
        text = "Hello 😀!"
        pattern = r"(?s)[A-Za-z]+|\s+|[.!]|."

        assert validate_coverage(text, pattern) is True

    def test_invalid_regex(self):
        text = "Hello world!"
        pattern = r"[A-Za-z"

        with pytest.raises(regex.error):
            validate_coverage(text, pattern)

    def test_gpt4_pattern_english(self):
        text = "Hello world!"
        tokens = pre_tokenize(text)

        assert tokens == ["Hello", " world", "!"]

    def test_gpt4_pattern_vietnamese(self):
        text = "Xin chào Việt Nam!"
        tokens = pre_tokenize(text)

        assert "".join(tokens) == text

    def test_gpt4_pattern_chinese(self):
        text = "你好世界"
        tokens = pre_tokenize(text)

        assert "".join(tokens) == text

    def test_gpt4_pattern_emoji(self):
        text = "Hello 😀!"
        tokens = pre_tokenize(text)

        assert "".join(tokens) == text

    def test_gpt4_pattern_numbers(self):
        text = "123456789"
        tokens = pre_tokenize(text)

        assert tokens == ["123", "456", "789"]

    @pytest.mark.parametrize(
    "text, expected",
    [
        ("I'm learning.", ["I", "'m", " learning", "."]),
        ("you're ready", ["you", "'re", " ready"]),
        ("they've arrived", ["they", "'ve", " arrived"]),
        ("Multiple    spaces", ["Multiple", "   ", " spaces"]),
        ("Line one\r\nLine two", ["Line", " one", "\r\n", "Line", " two"]),
        ("1234567890", ["123", "456", "789", "0"]),
        ("Hello!!!", ["Hello", "!!!"]),
        ("你好世界", ["你好世界"]),
        ("Hello 😀!", ["Hello", " 😀!"]),
        ("e\u0301", ["e", "\u0301"]),
    ],
    )
    def test_edge_cases(self, text, expected):
        tokens = pre_tokenize(text)

        assert tokens == expected
        assert "".join(tokens) == text