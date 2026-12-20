# passguard

[![CI](https://github.com/ZweeTy23/passguard/actions/workflows/ci.yml/badge.svg)](https://github.com/ZweeTy23/passguard/actions/workflows/ci.yml)
![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue)
![Dependencies: none](https://img.shields.io/badge/dependencies-none-brightgreen)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow.svg)](LICENSE)

A small, dependency-free command line tool for password hygiene.

## Features

- **Strength scoring**: entropy estimate with penalties for common passwords (including leetspeak variants), common words, keyboard walks, sequences and repeats.
- **Generator**: random passwords and passphrases built with Python's `secrets` module.
- **Breach check**: looks up a password in the Have I Been Pwned *Pwned Passwords* data using k-anonymity. The password never leaves your machine.
- **Offline mode**: `--offline` disables all network access.
- Python 3.9+, standard library only.

## Install

```bash
git clone https://github.com/ZweeTy23/passguard.git
cd passguard
pip install .
```

## Usage

```bash
passguard check                      # prompts for the password (hidden input)
echo "hunter2" | passguard check --stdin
passguard check --offline            # skip the breach lookup
passguard score -p "Tr0ub4dor&3"     # strength only, no network

passguard generate                   # 20-char password
passguard generate -l 32 --no-symbols
passguard generate --passphrase -w 6 --capitalize --separator " "
```

Exit codes for `check`: `0` ok, `1` weak, `2` network error or bad input, `3` found in a breach.

## How k-anonymity works

1. passguard computes the SHA-1 hash of the password locally.
2. It sends only the **first 5 hex characters** of the hash to `https://api.pwnedpasswords.com/range/<prefix>`.
3. The API returns every known breached hash suffix that shares that prefix (hundreds of candidates).
4. passguard compares the remaining 35 characters locally. A match means the password was breached.

The server cannot tell which of the returned suffixes, if any, you were checking. Requests also use the `Add-Padding` header so response sizes do not leak information.

## Development

```bash
pip install -e ".[dev]"
pytest
```

The network layer is injectable (`breach.check_password(password, fetcher=...)`), so tests run without internet access.

## Security notes

- Avoid `-p/--password` for real passwords: it ends up in shell history and process lists. Use the prompt or `--stdin`.
- SHA-1 is used only because the HIBP API requires it, not for storage.
- The strength score is a heuristic estimate, not a guarantee. The bundled common-password and word lists are intentionally small; the breach check is the stronger signal.
- The built-in passphrase list is small (about 250 words), so use 6 or more words for strong passphrases.
- A password absent from HIBP is not necessarily safe, and a breached one should never be used.

## License

MIT. See [LICENSE](LICENSE).