"""
Tests for the hash identifier module.

Run with: python -m pytest tests/ -v
"""

import pytest
from core.hash_identifier import identify_hash, validate_hash_format, get_hash_security_rating


class TestHashIdentification:
    def test_md5_hash(self):
        # MD5 of "password"
        md5 = "5f4dcc3b5aa765d61d8327deb882cf99"
        results = identify_hash(md5)
        types = [r.hash_type for r in results]
        assert "MD5" in types

    def test_sha1_hash(self):
        # SHA1 of "password"
        sha1 = "5baa61e4c9b93f3f0682250b6cf8331b7ee68fd8"
        results = identify_hash(sha1)
        types = [r.hash_type for r in results]
        assert "SHA-1" in types

    def test_sha256_hash(self):
        sha256 = "5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8"
        results = identify_hash(sha256)
        types = [r.hash_type for r in results]
        assert "SHA-256" in types

    def test_bcrypt_hash(self):
        bcrypt_hash = "$2b$12$LJ3m4sMZpJx2FPKnfe7HJeuWRnIFn5Ei0T19bDAMqjiA6zB6kTqzK"
        results = identify_hash(bcrypt_hash)
        types = [r.hash_type for r in results]
        assert "bcrypt" in types
        assert results[0].confidence == "high"

    def test_empty_string(self):
        results = identify_hash("")
        assert results == []

    def test_invalid_hash(self):
        results = identify_hash("not_a_hash_at_all")
        assert results == []

    def test_confidence_ordering(self):
        """High confidence results should come first."""
        bcrypt_hash = "$2a$10$N9qo8uLOickgx2ZMRZoMyeIjZAgcfl7p92ldGxad68LJZdL17lhWy"
        results = identify_hash(bcrypt_hash)
        if len(results) > 1:
            conf_order = {"high": 0, "medium": 1, "low": 2}
            for i in range(len(results) - 1):
                assert conf_order[results[i].confidence] <= conf_order[results[i+1].confidence]


class TestHashValidation:
    def test_valid_md5(self):
        assert validate_hash_format("5f4dcc3b5aa765d61d8327deb882cf99") is True

    def test_valid_sha256(self):
        h = "5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8"
        assert validate_hash_format(h) is True

    def test_invalid_length(self):
        assert validate_hash_format("abc123") is False

    def test_empty_input(self):
        assert validate_hash_format("") is False

    def test_bcrypt_format(self):
        h = "$2b$12$LJ3m4sMZpJx2FPKnfe7HJeuWRnIFn5Ei0T19bDAMqjiA6zB6kTqzK"
        assert validate_hash_format(h) is True


class TestSecurityRating:
    def test_md5_insecure(self):
        rating = get_hash_security_rating("MD5")
        assert rating["security"] == "insecure"

    def test_bcrypt_recommended(self):
        rating = get_hash_security_rating("bcrypt")
        assert rating["security"] == "recommended"

    def test_unknown_hash(self):
        rating = get_hash_security_rating("FakeHash")
        assert rating["security"] == "unknown"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
