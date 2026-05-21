"""
Dictionary Attack Simulator (Educational)
Demonstrates how weak passwords can be found through dictionary-based attacks.

DISCLAIMER: This module is for LOCAL EDUCATIONAL USE ONLY.
Do not use against any system or account without explicit authorization.

Author: Sahil Wade
"""

import hashlib
import threading
import time
import logging
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Optional, List

logger = logging.getLogger(__name__)


@dataclass
class AttackResult:
    """Results from a dictionary attack simulation."""
    target_hash: str
    hash_type: str
    found: bool = False
    plaintext: str = ""
    attempts: int = 0
    elapsed_time: float = 0.0
    wordlist_used: str = ""
    speed: float = 0.0  # attempts per second


@dataclass
class AttackProgress:
    """Tracks progress during an attack simulation."""
    total_words: int = 0
    current_word: int = 0
    percent: float = 0.0
    current_candidate: str = ""
    running: bool = False
    found: bool = False


class DictionaryAttackSimulator:
    """
    Simulates dictionary-based password auditing against local hash values.

    This is purely educational - demonstrates why weak passwords
    can be cracked quickly with a wordlist.
    """

    SUPPORTED_ALGORITHMS = ("md5", "sha1", "sha256", "sha512")

    def __init__(self):
        self._stop_event = threading.Event()
        self._progress = AttackProgress()
        self._lock = threading.Lock()

    @property
    def progress(self) -> AttackProgress:
        with self._lock:
            return AttackProgress(
                total_words=self._progress.total_words,
                current_word=self._progress.current_word,
                percent=self._progress.percent,
                current_candidate=self._progress.current_candidate,
                running=self._progress.running,
                found=self._progress.found,
            )

    def stop(self):
        """Signal the attack to stop."""
        self._stop_event.set()

    def _hash_candidate(self, candidate: str, algorithm: str) -> str:
        """Hash a candidate password with the specified algorithm."""
        encoded = candidate.encode("utf-8")
        if algorithm == "md5":
            return hashlib.md5(encoded).hexdigest()
        elif algorithm == "sha1":
            return hashlib.sha1(encoded).hexdigest()
        elif algorithm == "sha256":
            return hashlib.sha256(encoded).hexdigest()
        elif algorithm == "sha512":
            return hashlib.sha512(encoded).hexdigest()
        else:
            raise ValueError(f"Unsupported algorithm: {algorithm}")

    def _count_lines(self, wordlist_path: Path) -> int:
        """Count lines in wordlist file for progress tracking."""
        count = 0
        try:
            with open(wordlist_path, "r", encoding="utf-8", errors="ignore") as f:
                for _ in f:
                    count += 1
        except IOError as e:
            logger.error(f"Error counting wordlist lines: {e}")
        return count

    def run_attack(
        self,
        target_hash: str,
        algorithm: str,
        wordlist_path: str,
        on_progress: Optional[Callable] = None,
        on_complete: Optional[Callable] = None,
    ) -> AttackResult:
        """
        Run a dictionary attack simulation against a target hash.

        Args:
            target_hash: The hash to attempt to match
            algorithm: Hash algorithm (md5, sha1, sha256, sha512)
            wordlist_path: Path to the wordlist file
            on_progress: Optional callback for progress updates
            on_complete: Optional callback when attack finishes

        Returns:
            AttackResult with findings
        """
        self._stop_event.clear()
        target_hash = target_hash.strip().lower()
        algorithm = algorithm.lower()

        if algorithm not in self.SUPPORTED_ALGORITHMS:
            raise ValueError(
                f"Algorithm '{algorithm}' not supported. "
                f"Use one of: {self.SUPPORTED_ALGORITHMS}"
            )

        wl_path = Path(wordlist_path)
        if not wl_path.exists():
            raise FileNotFoundError(f"Wordlist not found: {wordlist_path}")

        # Count total for progress bar
        total_words = self._count_lines(wl_path)

        with self._lock:
            self._progress = AttackProgress(
                total_words=total_words,
                running=True,
            )

        result = AttackResult(
            target_hash=target_hash,
            hash_type=algorithm,
            wordlist_used=str(wl_path.name),
        )

        start_time = time.time()
        attempts = 0

        try:
            with open(wl_path, "r", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    if self._stop_event.is_set():
                        logger.info("Attack simulation stopped by user")
                        break

                    candidate = line.strip()
                    if not candidate:
                        continue

                    attempts += 1
                    hashed = self._hash_candidate(candidate, algorithm)

                    # Update progress periodically (every 100 attempts)
                    if attempts % 100 == 0:
                        with self._lock:
                            self._progress.current_word = attempts
                            self._progress.percent = (attempts / max(total_words, 1)) * 100
                            self._progress.current_candidate = candidate

                        if on_progress:
                            on_progress(self.progress)

                    if hashed == target_hash:
                        result.found = True
                        result.plaintext = candidate
                        with self._lock:
                            self._progress.found = True
                        logger.info(f"Match found after {attempts} attempts")
                        break

        except IOError as e:
            logger.error(f"Error reading wordlist: {e}")

        elapsed = time.time() - start_time
        result.attempts = attempts
        result.elapsed_time = round(elapsed, 3)
        result.speed = round(attempts / max(elapsed, 0.001), 1)

        with self._lock:
            self._progress.running = False
            self._progress.current_word = attempts
            self._progress.percent = 100.0 if result.found else (attempts / max(total_words, 1)) * 100

        if on_complete:
            on_complete(result)

        return result

    def run_attack_threaded(
        self,
        target_hash: str,
        algorithm: str,
        wordlist_path: str,
        on_progress: Optional[Callable] = None,
        on_complete: Optional[Callable] = None,
    ) -> threading.Thread:
        """
        Run attack in a background thread (non-blocking for UI).
        Returns the thread object for monitoring.
        """
        thread = threading.Thread(
            target=self.run_attack,
            args=(target_hash, algorithm, wordlist_path, on_progress, on_complete),
            daemon=True,
        )
        thread.start()
        return thread


def quick_hash(password: str, algorithm: str = "sha256") -> str:
    """Utility to quickly hash a password for testing purposes."""
    encoded = password.encode("utf-8")
    if algorithm == "md5":
        return hashlib.md5(encoded).hexdigest()
    elif algorithm == "sha1":
        return hashlib.sha1(encoded).hexdigest()
    elif algorithm == "sha256":
        return hashlib.sha256(encoded).hexdigest()
    elif algorithm == "sha512":
        return hashlib.sha512(encoded).hexdigest()
    else:
        raise ValueError(f"Unsupported: {algorithm}")
