"""Existing tests for the baseline pwdcheck module."""
import pwdcheck
import warnings
from pwdcheck import (
    length_score,
    has_digit,
    has_symbol,
    strength,
    is_common_password,
    assess_password,
)


def test_length_score():
    assert length_score("abc") == 0
    assert length_score("abcdefgh") == 1
    assert length_score("abcdefghijkl") == 2


def test_has_digit():
    assert has_digit("abc1") is True
    assert has_digit("abc") is False


def test_has_symbol():
    assert has_symbol("abc!") is True
    assert has_symbol("abc") is False


def test_strength_weak():
    assert strength("abc") == "weak"


def test_strength_strong():
    # length=2 (>=12) + digit=1 + symbol=1 => score 4 => strong
    assert strength("abcdefghijkl1!") == "strong"


# --- New tests: common-password blacklist ---------------------------------

def test_is_common_password_hit():
    assert is_common_password("password") is True
    assert is_common_password("password123") is True
    assert is_common_password("Password123") is True
    assert is_common_password("qwerty") is True
    assert is_common_password("QWERTY") is True


def test_is_common_password_miss():
    assert is_common_password("xK9!qw2zLm") is False
    assert is_common_password("") is False


def test_strength_downgraded_by_blacklist():
    # Without the blacklist branch, "Password123" scores medium.
    # length=11 -> length_score=1, has_digit -> +1,
    # no symbol -> total 2 => would be "medium". The blacklist must force "weak".
    assert strength("Password123") == "weak"


def test_assess_password_reports_score_checks_and_recommendations():
    result = assess_password("short1")

    assert result.score == 1
    assert result.strength == "weak"
    assert result.is_common is False
    assert result.meets_minimum_length is False
    assert result.has_digit is True
    assert result.has_symbol is False
    assert result.recommendations == (
        "Use at least 12 characters.",
        "Add a symbol.",
    )


def test_assess_password_preserves_boundaries_and_blacklist_downgrade():
    assert assess_password("1234567").meets_minimum_length is False
    assert assess_password("12345678").meets_minimum_length is True
    assert assess_password("abcdefghijkl").score == 2
    assert assess_password("Password123").is_common is True
    assert assess_password("Password123").strength == "weak"


def test_strength_keeps_existing_score_thresholds():
    assert strength("a" * 7) == "weak"
    assert strength("a" * 8) == "weak"
    assert strength("a" * 11 + "1") == "medium"
    assert strength("a" * 12) == "medium"
    assert strength("abcdefghijkl1!") == "strong"


def test_assess_password_strong_password_has_no_recommendations():
    result = assess_password("abcdefghijkl1!")

    assert result.score == 4
    assert result.strength == "strong"
    assert result.recommendations == ()


def test_main_hides_password_and_prints_assessment(monkeypatch, capsys):
    password = "private"
    prompts = []

    def fake_getpass(prompt):
        prompts.append(prompt)
        return password

    monkeypatch.setattr(pwdcheck.getpass, "getpass", fake_getpass)

    pwdcheck.main()

    output = capsys.readouterr().out
    assert prompts == ["Password to assess: "]
    assert "Strength: weak" in output
    assert "Use at least 12 characters." in output
    assert password not in output


def test_main_reports_no_additional_weaknesses(monkeypatch, capsys):
    monkeypatch.setattr(
        pwdcheck.getpass,
        "getpass",
        lambda prompt: "abcdefghijkl1!",
    )

    pwdcheck.main()

    output = capsys.readouterr().out
    assert "Strength: strong (score 4/4)" in output
    assert "No additional weaknesses found by this basic checker." in output


def test_main_cancels_when_hidden_input_is_unavailable(monkeypatch, capsys):
    def insecure_getpass(prompt):
        warnings.warn("echo fallback", pwdcheck.getpass.GetPassWarning)
        return "private"

    monkeypatch.setattr(pwdcheck.getpass, "getpass", insecure_getpass)

    pwdcheck.main()

    output = capsys.readouterr()
    assert "assessment cancelled" in output.err
    assert "private" not in output.out
    assert "private" not in output.err
#（注：内容由AI生成）
