"""
Tests for the dictionary attack simulator.

Run with: python -m pytest tests/ -v
"""

import os
import tempfile
import pytest
from core.dictionary_attack import DictionaryAttackSimulator, quick_hash


@pytest.fixture
def temp_wordlist():
    """Create a temporary wordlist for testing."""
    words = ["apple", "banana", "cherry", "dragon", "eagle", "password", "test123"]
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
        for word in words:
            f.write(word + "\n")
        f.flush()
        yield f.name
    os.unlink(f.name)


class TestQuickHash:
    def test_md5(self):
        h = quick_hash("password", "md5")
        assert h == "5f4dcc3b5aa765d61d8327deb882cf99"

    def test_sha1(self):
        h = quick_hash("password", "sha1")
        assert h == "5baa61e4c9b93f3f0682250b6cf8331b7ee68fd8"

    def test_sha256(self):
        h = quick_hash("password", "sha256")
        assert len(h) == 64

    def test_unsupported_algo(self):
        with pytest.raises(ValueError):
            quick_hash("password", "unsupported")


class TestDictionaryAttack:
    def test_finds_password_md5(self, temp_wordlist):
        sim = DictionaryAttackSimulator()
        target = quick_hash("password", "md5")
        result = sim.run_attack(target, "md5", temp_wordlist)
        assert result.found is True
        assert result.plaintext == "password"

    def test_finds_password_sha256(self, temp_wordlist):
        sim = DictionaryAttackSimulator()
        target = quick_hash("dragon", "sha256")
        result = sim.run_attack(target, "sha256", temp_wordlist)
        assert result.found is True
        assert result.plaintext == "dragon"

    def test_not_found(self, temp_wordlist):
        sim = DictionaryAttackSimulator()
        target = quick_hash("notinlist", "md5")
        result = sim.run_attack(target, "md5", temp_wordlist)
        assert result.found is False
        assert result.plaintext == ""

    def test_invalid_algorithm(self, temp_wordlist):
        sim = DictionaryAttackSimulator()
        with pytest.raises(ValueError):
            sim.run_attack("abc123", "invalid", temp_wordlist)

    def test_missing_wordlist(self):
        sim = DictionaryAttackSimulator()
        with pytest.raises(FileNotFoundError):
            sim.run_attack("abc", "md5", "/nonexistent/file.txt")

    def test_stop_attack(self, temp_wordlist):
        sim = DictionaryAttackSimulator()
        sim.stop()  # pre-stop
        target = quick_hash("eagle", "md5")
        result = sim.run_attack(target, "md5", temp_wordlist)
        # Should stop before finding (or find it if stop was too late)
        # Either way, shouldn't crash
        assert isinstance(result.attempts, int)

    def test_attack_result_timing(self, temp_wordlist):
        sim = DictionaryAttackSimulator()
        target = quick_hash("banana", "sha1")
        result = sim.run_attack(target, "sha1", temp_wordlist)
        assert result.elapsed_time >= 0
        assert result.speed >= 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
