import pytest

from portfolio_ci_demo.app import normalize_text, risk_score


def test_normalize_text_collapses_whitespace():
    assert normalize_text("  hello   world  ") == "hello world"


def test_risk_score_basic():
    assert risk_score(3, 4) == 12


@pytest.mark.parametrize("severity,likelihood", [(0, 1), (6, 1), (1, 0), (1, 6)])
def test_risk_score_range(severity, likelihood):
    with pytest.raises(ValueError):
        risk_score(severity, likelihood)


def test_risk_score_type():
    with pytest.raises(TypeError):
        risk_score("3", 4)  # type: ignore[arg-type]
