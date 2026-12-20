# Contributing

Thanks for helping improve passguard.

1. Fork the repo and create a feature branch.
2. Set up: `python -m venv .venv && pip install -e ".[dev]"`
3. Run tests: `pytest`. Tests must never touch the network; mock the fetcher.
4. Keep the package stdlib-only and compatible with Python 3.9+.
5. Open a pull request describing the change and why.

Security issues: please open a private security advisory on GitHub instead of a public issue.