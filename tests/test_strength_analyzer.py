"""
Tests for the password strength analyzer module.

Run with: python -m pytest tests/ -v
"""

import pytest
from core.strength_analyzer import (
    analyze_password,
    calculate_entropy,
    detect_keyboard_patterns,
    detect_sequential,
    detect_repeated_chars,
    check_common_substitutions,
)


class TestEntropyCalculation:
    def test_empty_password(self):
        assert calculate_entropy("") == 0.0

    def test_short_lowercase(self):
        entropy = calculate_entropy("abc")
        # 3 chars * log2(26) ~ 14.1
        assert 14 < entropy < 15

    def test_mixed_case_digits(self):
        entropy = calculate_entropy("Abc123")
        # 6 chars * log2(62) ~ 35.7
        assert 35 < entropy < 36

    def test_longer_password_more_entropy(self):
        short = calculate_entropy("Pass1")
        long = calculate_entropy("Password123!")
        assert long > short


class TestPatternDetection:
    def test_keyboard_qwerty(self):
        assert detect_keyboard_patterns("qwerty") is True

    def test_keyboard_asdf(self):
        assert detect_keyboard_patterns("asdfgh") is True

    def test_no_keyboard_pattern(self):
        assert detect_keyboard_patterns("xkjm") is False

    def test_sequential_abc(self):
        assert detect_sequential("abc") is True

    def test_sequential_123(self):
        assert detect_sequential("123") is True

    def test_no_sequential(self):
        assert detect_sequential("xz") is False

    def test_repeated_chars(self):
        assert detect_repeated_chars("aaa") is True

    def test_no_repeated(self):
        assert detect_repeated_chars("abc") is False

    def test_common_substitution(self):
        assert check_common_substitutions("p@ssw0rd") is True

    def test_no_substitution(self):
        assert check_common_substitutions("xK9#mQ2v") is False


class TestAnalyzePassword:
    def test_empty_password(self):
        result = analyze_password("")
        assert result.score == 0
        assert result.rating == "weak"

    def test_common_password(self):
        result = analyze_password("password")
        assert result.is_common is True
        assert result.rating in ("weak", "fair")

    def test_strong_password(self):
        result = analyze_password("X9$kQ2#vL8mP!")
        assert result.score >= 65
        assert result.rating in ("strong", "very strong")

    def test_short_password(self):
        result = analyze_password("ab1")
        assert "too short" in result.issues[0].lower()

    def test_all_character_types(self):
        result = analyze_password("Abc123!@#xyz")
        assert result.has_upper is True
        assert result.has_lower is True
        assert result.has_digit is True
        assert result.has_special is True

    def test_only_numbers(self):
        result = analyze_password("12345678")
        assert result.has_upper is False
        assert result.has_lower is False
        assert result.has_digit is True
        assert result.has_special is False


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
