"""
Hash Identifier Module
Identifies common hash types based on format, length, and prefix patterns.

Supports: MD5, SHA1, SHA256, SHA512, bcrypt, NTLM
Educational use only.

Author: Sahil Wade
"""

import re
from dataclasses import dataclass
from typing import Optional


@dataclass
class HashInfo:
    """Information about an identified hash."""
    hash_value: str
    hash_type: str
    confidence: str  # high, medium, low
    description: str
    bit_length: Optional[int] = None
    is_salted: bool = False


# Hash patterns - order matters (more specific first)
HASH_PATTERNS = [
    {
        "name": "bcrypt",
        "regex": r"^\$2[aby]?\$\d{2}\$.{53}$",
        "description": "bcrypt adaptive hash (Blowfish-based)",
        "bit_length": 184,
        "is_salted": True,
        "confidence": "high",
    },
    {
        "name": "SHA-512",
        "regex": r"^[a-fA-F0-9]{128}$",
        "description": "SHA-512 hash (512-bit digest)",
        "bit_length": 512,
        "is_salted": False,
        "confidence": "medium",
    },
    {
        "name": "SHA-256",
        "regex": r"^[a-fA-F0-9]{64}$",
        "description": "SHA-256 hash (256-bit digest)",
        "bit_length": 256,
        "is_salted": False,
        "confidence": "medium",
    },
    {
        "name": "SHA-1",
        "regex": r"^[a-fA-F0-9]{40}$",
        "description": "SHA-1 hash (160-bit, deprecated for security)",
        "bit_length": 160,
        "is_salted": False,
        "confidence": "medium",
    },
    {
        "name": "MD5",
        "regex": r"^[a-fA-F0-9]{32}$",
        "description": "MD5 hash (128-bit, considered insecure)",
        "bit_length": 128,
        "is_salted": False,
        "confidence": "medium",
    },
    {
        "name": "NTLM",
        "regex": r"^[a-fA-F0-9]{32}$",
        "description": "NTLM hash (Windows authentication)",
        "bit_length": 128,
        "is_salted": False,
        "confidence": "low",  # same length as MD5
    },
    {
        "name": "MySQL 4.1+",
        "regex": r"^\*[A-F0-9]{40}$",
        "description": "MySQL 4.1+ password hash",
        "bit_length": 160,
        "is_salted": False,
        "confidence": "high",
    },
]


def identify_hash(hash_string: str) -> list:
    """
    Identify possible hash types for a given hash string.

    Returns a list of HashInfo objects sorted by confidence.
    Multiple results possible since some hashes share the same format.
    """
    hash_string = hash_string.strip()

    if not hash_string:
        return []

    results = []

    for pattern in HASH_PATTERNS:
        if re.match(pattern["regex"], hash_string):
            info = HashInfo(
                hash_value=hash_string,
                hash_type=pattern["name"],
                confidence=pattern["confidence"],
                description=pattern["description"],
                bit_length=pattern.get("bit_length"),
                is_salted=pattern.get("is_salted", False),
            )
            results.append(info)

    # Sort by confidence level
    confidence_order = {"high": 0, "medium": 1, "low": 2}
    results.sort(key=lambda x: confidence_order.get(x.confidence, 99))

    return results


def get_hash_security_rating(hash_type: str) -> dict:
    """
    Returns security information about a hash algorithm.
    Useful for educational display in the UI.
    """
    ratings = {
        "MD5": {
            "security": "insecure",
            "notes": "Vulnerable to collision attacks. Should not be used for passwords.",
            "year_deprecated": 2004,
            "recommendation": "Migrate to SHA-256 or bcrypt",
        },
        "SHA-1": {
            "security": "weak",
            "notes": "Collision attacks demonstrated in 2017 (SHAttered). Avoid for new systems.",
            "year_deprecated": 2017,
            "recommendation": "Use SHA-256 or stronger",
        },
        "SHA-256": {
            "security": "secure",
            "notes": "Part of SHA-2 family. Safe for integrity checks but use bcrypt/argon2 for passwords.",
            "year_deprecated": None,
            "recommendation": "Good for checksums; use bcrypt for password hashing",
        },
        "SHA-512": {
            "security": "secure",
            "notes": "Stronger variant of SHA-2. Good for integrity verification.",
            "year_deprecated": None,
            "recommendation": "Suitable for most hashing needs",
        },
        "bcrypt": {
            "security": "recommended",
            "notes": "Adaptive function with built-in salt. Industry standard for password storage.",
            "year_deprecated": None,
            "recommendation": "Recommended for password hashing",
        },
        "NTLM": {
            "security": "insecure",
            "notes": "Legacy Windows authentication hash. No salt, MD4-based internally.",
            "year_deprecated": 2010,
            "recommendation": "Migrate to Kerberos or modern auth",
        },
    }

    return ratings.get(hash_type, {
        "security": "unknown",
        "notes": "No security information available for this hash type.",
        "year_deprecated": None,
        "recommendation": "Research this algorithm before use",
    })


def validate_hash_format(hash_string: str) -> bool:
    """Quick check if a string looks like it could be a hash."""
    hash_string = hash_string.strip()
    if not hash_string:
        return False

    # bcrypt format
    if hash_string.startswith("$2"):
        return bool(re.match(r"^\$2[aby]?\$\d{2}\$.{53}$", hash_string))

    # Hex-based hashes
    if re.match(r"^[a-fA-F0-9]+$", hash_string):
        return len(hash_string) in (32, 40, 64, 128)

    # MySQL style
    if hash_string.startswith("*"):
        return bool(re.match(r"^\*[A-F0-9]{40}$", hash_string))

    return False
