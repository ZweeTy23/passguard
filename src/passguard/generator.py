"""Cryptographically secure password and passphrase generation."""

import math
import secrets
import string

from .wordlists import PASSPHRASE_WORDS

SYMBOLS = "!@#$%^&*()-_=+[]{};:,.?"


def generate_password(length: int = 20, symbols: bool = True) -> str:
    if length < 8:
        raise ValueError("length must be at least 8")
    pools = [string.ascii_lowercase, string.ascii_uppercase, string.digits]
    if symbols:
        pools.append(SYMBOLS)
    alphabet = "".join(pools)
    chars = [secrets.choice(p) for p in pools]
    chars += [secrets.choice(alphabet) for _ in range(length - len(chars))]
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


def generate_passphrase(words: int = 5, separator: str = "-", capitalize: bool = False) -> str:
    if words < 3:
        raise ValueError("words must be at least 3")
    picked = [secrets.choice(PASSPHRASE_WORDS) for _ in range(words)]
    if capitalize:
        picked = [w.capitalize() for w in picked]
    return separator.join(picked)


def passphrase_entropy(words: int) -> float:
    return words * math.log2(len(PASSPHRASE_WORDS))