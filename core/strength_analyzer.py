"""
Password Strength Analyzer
Evaluates password security based on entropy, patterns, and known weaknesses.

Author: Sahil Wade
"""

import math
import re
import string
from dataclasses import dataclass, field
from typing import List


# Common passwords - just a subset for quick checks
# Full list loaded from wordlists/ at runtime
COMMON_PASSWORDS = {
    "password", "123456", "12345678", "qwerty", "abc123",
    "monkey", "1234567", "letmein", "trustno1", "dragon",
    "baseball", "iloveyou", "master", "sunshine", "ashley",
    "michael", "shadow", "123123", "654321", "password1",
    "admin", "welcome", "hello", "charlie", "donald",
    "football", "batman", "access", "hello123", "000000",
}

# Keyboard patterns to detect
KEYBOARD_ROWS = [
    "qwertyuiop",
    "asdfghjkl",
    "zxcvbnm",
    "1234567890",
]

SEQUENTIAL_CHARS = string.ascii_lowercase + string.digits


@dataclass
class StrengthResult:
    """Result of a password strength analysis."""
    password: str
    score: int  # 0-100
    rating: str  # weak, fair, moderate, strong, very strong
    entropy: float
    length: int
    issues: List[str] = field(default_factory=list)
    recommendations: List[str] = field(default_factory=list)
    has_upper: bool = False
    has_lower: bool = False
    has_digit: bool = False
    has_special: bool = False
    is_common: bool = False
    has_patterns: bool = False


def calculate_entropy(password: str) -> float:
    """
    Calculate Shannon entropy of a password.
    Higher entropy = more randomness = harder to guess.
    """
    if not password:
        return 0.0

    # Determine character pool size
    pool_size = 0
    if re.search(r'[a-z]', password):
        pool_size += 26
    if re.search(r'[A-Z]', password):
        pool_size += 26
    if re.search(r'[0-9]', password):
        pool_size += 10
    if re.search(r'[^a-zA-Z0-9]', password):
        pool_size += 33  # common special characters

    if pool_size == 0:
        return 0.0

    entropy = len(password) * math.log2(pool_size)
    return round(entropy, 2)


def detect_keyboard_patterns(password: str) -> bool:
    """Check if password contains keyboard walk patterns (e.g., qwerty, asdf)."""
    lower = password.lower()
    for row in KEYBOARD_ROWS:
        for i in range(len(row) - 3):
            if row[i:i+4] in lower:
                return True
            # reversed
            if row[i:i+4][::-1] in lower:
                return True
    return False


def detect_sequential(password: str) -> bool:
    """Detect sequential character patterns like abc, 123, etc."""
    lower = password.lower()
    for i in range(len(lower) - 2):
        chunk = lower[i:i+3]
        if chunk in SEQUENTIAL_CHARS:
            return True
        # check reversed sequential
        if chunk[::-1] in SEQUENTIAL_CHARS and len(set(chunk)) == 3:
            return True
    return False


def detect_repeated_chars(password: str) -> bool:
    """Check for excessive character repetition."""
    if len(password) < 3:
        return False
    for i in range(len(password) - 2):
        if password[i] == password[i+1] == password[i+2]:
            return True
    return False


def check_common_substitutions(password: str) -> bool:
    """
    Check if password is a common word with leet-speak substitutions.
    e.g., p@ssw0rd, adm1n
    """
    # Simple substitution map
    subs = {'@': 'a', '0': 'o', '1': 'i', '3': 'e', '$': 's', '!': 'i', '5': 's'}
    decoded = ""
    for ch in password.lower():
        decoded += subs.get(ch, ch)

    return decoded in COMMON_PASSWORDS


def analyze_password(password: str, common_passwords: set = None) -> StrengthResult:
    """
    Main analysis function. Returns a detailed StrengthResult.

    Args:
        password: The password string to analyze
        common_passwords: Optional extended set of common passwords to check against
    """
    if common_passwords is None:
        common_passwords = COMMON_PASSWORDS

    result = StrengthResult(
        password=password,
        score=0,
        rating="weak",
        entropy=0.0,
        length=len(password),
    )

    if not password:
        result.issues.append("Password is empty")
        result.recommendations.append("Enter a password to analyze")
        return result

    # Character composition
    result.has_upper = bool(re.search(r'[A-Z]', password))
    result.has_lower = bool(re.search(r'[a-z]', password))
    result.has_digit = bool(re.search(r'[0-9]', password))
    result.has_special = bool(re.search(r'[^a-zA-Z0-9]', password))

    # Entropy calculation
    result.entropy = calculate_entropy(password)

    # Check against common passwords
    result.is_common = (
        password.lower() in common_passwords or
        check_common_substitutions(password)
    )

    # Pattern detection
    has_keyboard = detect_keyboard_patterns(password)
    has_sequential = detect_sequential(password)
    has_repeated = detect_repeated_chars(password)
    result.has_patterns = has_keyboard or has_sequential or has_repeated

    # --- Scoring ---
    score = 0

    # Length scoring (max 30 pts)
    if result.length >= 16:
        score += 30
    elif result.length >= 12:
        score += 25
    elif result.length >= 10:
        score += 20
    elif result.length >= 8:
        score += 15
    elif result.length >= 6:
        score += 8
    else:
        score += 3

    # Character diversity (max 25 pts)
    diversity_count = sum([result.has_upper, result.has_lower, result.has_digit, result.has_special])
    score += diversity_count * 6  # up to 24

    # Entropy bonus (max 25 pts)
    if result.entropy >= 60:
        score += 25
    elif result.entropy >= 45:
        score += 20
    elif result.entropy >= 35:
        score += 15
    elif result.entropy >= 25:
        score += 10
    else:
        score += 5

    # Penalties
    if result.is_common:
        score -= 30
    if has_keyboard:
        score -= 15
    if has_sequential:
        score -= 10
    if has_repeated:
        score -= 10

    # Clamp score
    score = max(0, min(100, score))
    result.score = score

    # Determine rating
    if score >= 80:
        result.rating = "very strong"
    elif score >= 65:
        result.rating = "strong"
    elif score >= 45:
        result.rating = "moderate"
    elif score >= 25:
        result.rating = "fair"
    else:
        result.rating = "weak"

    # Build issues list
    if result.length < 8:
        result.issues.append("Password is too short (minimum 8 characters recommended)")
    if not result.has_upper:
        result.issues.append("No uppercase letters")
    if not result.has_lower:
        result.issues.append("No lowercase letters")
    if not result.has_digit:
        result.issues.append("No numbers")
    if not result.has_special:
        result.issues.append("No special characters")
    if result.is_common:
        result.issues.append("Password matches a commonly used password")
    if has_keyboard:
        result.issues.append("Contains keyboard pattern (e.g., qwerty)")
    if has_sequential:
        result.issues.append("Contains sequential characters")
    if has_repeated:
        result.issues.append("Contains repeated characters (e.g., aaa)")

    # Recommendations
    if result.length < 12:
        result.recommendations.append("Use at least 12 characters for better security")
    if diversity_count < 3:
        result.recommendations.append("Mix uppercase, lowercase, numbers, and symbols")
    if result.is_common:
        result.recommendations.append("Avoid common passwords - use a passphrase instead")
    if result.has_patterns:
        result.recommendations.append("Avoid predictable patterns like keyboard walks")
    if not result.recommendations:
        result.recommendations.append("Good password! Consider using a password manager")

    return result
