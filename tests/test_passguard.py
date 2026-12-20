import hashlib

import pytest

from passguard import breach, cli, generator, strength


def test_sha1_split():
    prefix, suffix = breach.sha1_split("password")
    assert prefix == "5BAA6"
    assert suffix == "1E4C9B93F3F0682250B6CF8331B7EE68FD8"


def test_check_password_sends_only_prefix():
    seen = []
    suffix = breach.sha1_split("hunter2")[1]

    def fake(prefix):
        seen.append(prefix)
        return f"0000000000000000000000000000000000A:1\r\n{suffix}:42\r\n"

    assert breach.check_password("hunter2", fake) == 42
    assert seen == [hashlib.sha1(b"hunter2").hexdigest().upper()[:5]]
    assert len(seen[0]) == 5


def test_check_password_not_found():
    assert breach.check_password("x-unique-9f3!", lambda p: "ABC:3\r\n") == 0


def test_padding_zero_counts():
    suffix = breach.sha1_split("pw")[1]
    assert breach.parse_range(f"{suffix}:0", suffix) == 0


def test_strength_common_is_weak():
    r = strength.evaluate("password")
    assert r.score == 0 and any("common" in i for i in r.issues)


def test_leet_common():
    assert strength.is_common("P@ssw0rd")


def test_keyboard_walk_and_sequence():
    assert strength.has_keyboard_walk("xxqwertyxx")
    assert strength.has_sequence("abcd")
    assert not strength.has_sequence("a1c9")


def test_strong_password():
    r = strength.evaluate("vK9#mQ2$zLp7!xWe4Rt")
    assert r.score >= 3


def test_empty():
    assert strength.evaluate("").score == 0


def test_generate_password_composition():
    pw = generator.generate_password(24)
    assert len(pw) == 24
    assert any(c.islower() for c in pw) and any(c.isupper() for c in pw)
    assert any(c.isdigit() for c in pw) and any(c in generator.SYMBOLS for c in pw)


def test_generate_no_symbols_and_validation():
    pw = generator.generate_password(16, symbols=False)
    assert pw.isalnum()
    with pytest.raises(ValueError):
        generator.generate_password(4)
    with pytest.raises(ValueError):
        generator.generate_passphrase(2)


def test_passphrase():
    pp = generator.generate_passphrase(6, ".", True)
    parts = pp.split(".")
    assert len(parts) == 6 and all(w[0].isupper() for w in parts)
    assert generator.passphrase_entropy(6) > 40


def test_cli_offline(capsys):
    assert cli.main(["check", "-p", "correct-horse-battery-vK9#", "--offline"]) == 0
    assert "skipped" in capsys.readouterr().out


def test_cli_breached(monkeypatch, capsys):
    monkeypatch.setattr(breach, "default_fetcher", lambda p: f"{breach.sha1_split('abc')[1]}:7")
    monkeypatch.setattr(breach.check_password, "__defaults__", (breach.default_fetcher,))
    assert cli.main(["check", "-p", "abc"]) == 3
    assert "FOUND" in capsys.readouterr().out


def test_cli_network_error(monkeypatch, capsys):
    def boom(prefix):
        raise breach.BreachCheckError("down")

    monkeypatch.setattr(breach.check_password, "__defaults__", (boom,))
    assert cli.main(["check", "-p", "abc"]) == 2


def test_cli_generate(capsys):
    assert cli.main(["generate", "--passphrase", "-w", "4"]) == 0
    assert len(capsys.readouterr().out.strip().split("-")) == 4