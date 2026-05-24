import re


def normalize_text(value: str) -> str:
    value = value.strip()
    value = re.sub(r"\s+", " ", value)
    return value


def risk_score(severity: int, likelihood: int) -> int:
    if not isinstance(severity, int) or not isinstance(likelihood, int):
        raise TypeError("severity and likelihood must be integers")
    if severity < 1 or severity > 5:
        raise ValueError("severity must be between 1 and 5")
    if likelihood < 1 or likelihood > 5:
        raise ValueError("likelihood must be between 1 and 5")
    return severity * likelihood
