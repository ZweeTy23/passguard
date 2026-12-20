"""Breach lookup via the HIBP Pwned Passwords range API (k-anonymity)."""

import hashlib
import urllib.request
from typing import Callable, Tuple

API_URL = "https://api.pwnedpasswords.com/range/"

Fetcher = Callable[[str], str]


class BreachCheckError(RuntimeError):
    pass


def sha1_split(password: str) -> Tuple[str, str]:
    digest = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()  # nosec: required by HIBP API
    return digest[:5], digest[5:]


def default_fetcher(prefix: str, timeout: float = 10.0) -> str:
    req = urllib.request.Request(
        API_URL + prefix,
        headers={"User-Agent": "passguard", "Add-Padding": "true"},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:  # nosec: fixed https URL
            return resp.read().decode("utf-8")
    except Exception as exc:
        raise BreachCheckError(f"HIBP request failed: {exc}") from exc


def parse_range(body: str, suffix: str) -> int:
    for line in body.splitlines():
        name, _, count = line.strip().partition(":")
        if name.upper() == suffix:
            try:
                return int(count)
            except ValueError:
                return 0
    return 0


def check_password(password: str, fetcher: Fetcher = default_fetcher) -> int:
    """Return times the password appears in known breaches (0 if none).

    Only the first 5 hex characters of the SHA-1 hash are sent.
    """
    prefix, suffix = sha1_split(password)
    return parse_range(fetcher(prefix), suffix)