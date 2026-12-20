"""Command line interface."""

import argparse
import getpass
import sys
from typing import List, Optional

from . import __version__, breach, generator, strength


def _read_password(args) -> str:
    if args.password is not None:
        return args.password
    if args.stdin:
        return sys.stdin.readline().rstrip("\r\n")
    return getpass.getpass("Password: ")


def _cmd_check(args) -> int:
    pw = _read_password(args)
    res = strength.evaluate(pw)
    print(f"Strength: {res.label} ({res.score}/4), ~{res.entropy_bits} bits")
    for issue in res.issues:
        print(f"  - {issue}")
    if args.offline:
        print("Breach check: skipped (offline)")
        return 0 if res.score >= 2 else 1
    try:
        count = breach.check_password(pw)
    except breach.BreachCheckError as exc:
        print(f"Breach check: error ({exc})", file=sys.stderr)
        return 2
    if count:
        print(f"Breach check: FOUND in {count} known breaches. Do not use it.")
        return 3
    print("Breach check: not found in known breaches")
    return 0 if res.score >= 2 else 1


def _cmd_score(args) -> int:
    args.offline = True
    return _cmd_check(args)


def _cmd_generate(args) -> int:
    try:
        if args.passphrase:
            print(generator.generate_passphrase(args.words, args.separator, args.capitalize))
        else:
            print(generator.generate_password(args.length, not args.no_symbols))
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="passguard", description="Password hygiene toolkit")
    p.add_argument("--version", action="version", version=f"passguard {__version__}")
    sub = p.add_subparsers(dest="command", required=True)

    for name, fn, help_ in (("check", _cmd_check, "score strength and check breaches"),
                            ("score", _cmd_score, "score strength only (no network)")):
        s = sub.add_parser(name, help=help_)
        s.add_argument("-p", "--password", help="password (visible in shell history; prefer prompt/stdin)")
        s.add_argument("--stdin", action="store_true", help="read password from stdin")
        if name == "check":
            s.add_argument("--offline", action="store_true", help="skip the HIBP lookup")
        s.set_defaults(func=fn)

    g = sub.add_parser("generate", help="generate a password or passphrase")
    g.add_argument("--passphrase", action="store_true")
    g.add_argument("-l", "--length", type=int, default=20)
    g.add_argument("-w", "--words", type=int, default=5)
    g.add_argument("--separator", default="-")
    g.add_argument("--capitalize", action="store_true")
    g.add_argument("--no-symbols", action="store_true")
    g.set_defaults(func=_cmd_generate)
    return p


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())