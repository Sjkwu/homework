"""A small password strength checker with a local common-password blacklist."""

import getpass
import sys
import warnings
from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class PasswordAssessment:
    """Detailed result from the local password checks."""

    score: int
    strength: str
    is_common: bool
    meets_minimum_length: bool
    has_digit: bool
    has_symbol: bool
    recommendations: Tuple[str, ...]


def length_score(password: str) -> int:
    """Return 0..2 based on length."""
    n = len(password)
    if n < 8:
        return 0
    if n < 12:
        return 1
    return 2


def has_digit(password: str) -> bool:
    return any(ch.isdigit() for ch in password)


def has_symbol(password: str) -> bool:
    symbols = "!@#$%^&*()-_=+[]{};:,.?/"
    return any(ch in symbols for ch in password)


# A small local static blacklist of extremely common weak passwords.
# Comparison is case-insensitive (see is_common_password).
COMMON_PASSWORDS = frozenset(
    {
        "password",
        "password1",
        "password123",
        "123456",
        "12345678",
        "123456789",
        "qwerty",
        "abc123",
        "iloveyou",
        "admin",
        "letmein",
        "welcome",
    }
)


def is_common_password(password: str) -> bool:
    """Return True if the password case-insensitively matches the local blacklist."""
    return password.lower() in COMMON_PASSWORDS


def assess_password(password: str) -> PasswordAssessment:
    """Return a score, strength label, check results, and actionable recommendations.

    A password that hits the common-password blacklist is always downgraded
    to 'weak', regardless of length / digit / symbol score. The score still
    reflects only the length, digit, and symbol checks.
    """
    score = length_score(password)
    digit_present = has_digit(password)
    symbol_present = has_symbol(password)
    common = is_common_password(password)
    if digit_present:
        score += 1
    if symbol_present:
        score += 1
    if common or score <= 1:
        level = "weak"
    elif score <= 3:
        level = "medium"
    else:
        level = "strong"

    recommendations = []
    if common:
        recommendations.append("Avoid this common password.")
    if len(password) < 12:
        recommendations.append("Use at least 12 characters.")
    if not digit_present:
        recommendations.append("Add a digit.")
    if not symbol_present:
        recommendations.append("Add a symbol.")

    return PasswordAssessment(
        score=score,
        strength=level,
        is_common=common,
        meets_minimum_length=len(password) >= 8,
        has_digit=digit_present,
        has_symbol=symbol_present,
        recommendations=tuple(recommendations),
    )


def strength(password: str) -> str:
    """Return 'weak', 'medium' or 'strong' using the existing scoring rules."""
    return assess_password(password).strength


def main() -> None:
    """Prompt for a password without echoing it and print its local assessment."""
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("error", getpass.GetPassWarning)
            password = getpass.getpass("Password to assess: ")
    except getpass.GetPassWarning:
        print(
            "Secure password input is unavailable; assessment cancelled.",
            file=sys.stderr,
        )
        return
    assessment = assess_password(password)
    print("Strength: {} (score {}/4)".format(assessment.strength, assessment.score))
    if assessment.recommendations:
        print("Recommendations:")
        for recommendation in assessment.recommendations:
            print("- {}".format(recommendation))
    else:
        print("No additional weaknesses found by this basic checker.")


if __name__ == "__main__":
    main()
#（注：内容由AI生成）
