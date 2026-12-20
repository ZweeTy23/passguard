"""Password strength estimation."""

import math
import re
from dataclasses import dataclass, field
from typing import List

from .wordlists import COMMON_PASSWORDS, COMMON_WORDS, KEYBOARD_ROWS

_LEET = str.maketrans({"0": "o", "1": "l", "3": "e", "4": "a", "5": "s", "7": "t", "@": "a", "$": "s", "!": "i"})


@dataclass
class StrengthResult:
    score: int  # 0-4
    label: str
    entropy_bits: float
    issues: List[str] = field(default_factory=list)


def charset_size(password: str) -> int:
    size = 0
    if re.search(r"[a-z]", password):
        size += 26
    if re.search(r"[A-Z]", password):
        size += 26
    if re.search(r"\d", password):
        size += 10
    if re.search(r"[^A-Za-z0-9]", password):
        size += 33
    return size


def raw_entropy(password: str) -> float:
    size = charset_size(password)
    return len(password) * math.log2(size) if size else 0.0


def has_keyboard_walk(password: str, min_len: int = 4) -> bool:
    low = password.lower()
    for row in KEYBOARD_ROWS:
        for seq in (row, row[::-1]):
            for i in range(len(seq) - min_len + 1):
                if seq[i:i + min_len] in low:
                    return True
    return False


def has_sequence(password: str, min_len: int = 4) -> bool:
    run = 1
    for a, b in zip(password, password[1:]):
        if ord(b) - ord(a) in (1, -1) and a.isalnum() and b.isalnum():
            run += 1
            if run >= min_len:
                return True
        else:
            run = 1
    return False


def has_repeats(password: str) -> bool:
    return re.search(r"(.)\1{2,}", password) is not None or re.fullmatch(r"(.{1,3})\1+", password) is not None


def is_common(password: str) -> bool:
    low = password.lower()
    return low in COMMON_PASSWORDS or low.translate(_LEET) in COMMON_PASSWORDS


def contains_common_word(password: str) -> bool:
    plain = password.lower().translate(_LEET)
    return any(w in plain for w in COMMON_WORDS)


def evaluate(password: str) -> StrengthResult:
    issues: List[str] = []
    entropy = raw_entropy(password)
    if not password:
        return StrengthResult(0, "very weak", 0.0, ["empty password"])
    if is_common(password):
        issues.append("appears in common password list")
        entropy = min(entropy, 10.0)
    elif contains_common_word(password):
        issues.append("contains a common word")
        entropy *= 0.6
    if has_keyboard_walk(password):
        issues.append("contains keyboard walk")
        entropy *= 0.7
    if has_sequence(password):
        issues.append("contains sequential characters")
        entropy *= 0.8
    if has_repeats(password):
        issues.append("contains repeated characters")
        entropy *= 0.7
    if len(password) < 8:
        issues.append("shorter than 8 characters")
    entropy = round(entropy, 1)
    if entropy < 28:
        score, label = 0, "very weak"
    elif entropy < 36:
        score, label = 1, "weak"
    elif entropy < 60:
        score, label = 2, "fair"
    elif entropy < 80:
        score, label = 3, "strong"
    else:
        score, label = 4, "very strong"
    return StrengthResult(score, label, entropy, issues)