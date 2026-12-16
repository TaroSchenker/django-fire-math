"""Django model and form validators for bounded FIRE modelling assumptions."""

from __future__ import annotations

import math
from django.core.exceptions import ValidationError


def _as_finite_float(value, field_label: str) -> float:
    try:
        num = float(value)
    except (TypeError, ValueError) as exc:
        raise ValidationError(f"{field_label} must be a valid number.") from exc
    if not math.isfinite(num):
        raise ValidationError(f"{field_label} must be finite.")
    return num


def validate_withdrawal_rate(value) -> None:
    """Validate annual withdrawal rate percentage within [0.5, 20.0]."""
    num = _as_finite_float(value, "Withdrawal rate")
    if num < 0.5 or num > 20.0:
        raise ValidationError("Withdrawal rate must be between 0.5% and 20.0%.")


def validate_expected_return(value) -> None:
    """Validate annual return assumption percentage within [-20.0, 30.0]."""
    num = _as_finite_float(value, "Expected return")
    if num < -20.0 or num > 30.0:
        raise ValidationError("Expected annual return must be between -20.0% and 30.0%.")


def validate_inflation_rate(value) -> None:
    """Validate annual inflation assumption percentage within [-5.0, 20.0]."""
    num = _as_finite_float(value, "Inflation rate")
    if num < -5.0 or num > 20.0:
        raise ValidationError("Inflation rate must be between -5.0% and 20.0%.")


def validate_savings_rate(value) -> None:
    """Validate savings rate percentage within [0.0, 100.0]."""
    num = _as_finite_float(value, "Savings rate")
    if num < 0.0 or num > 100.0:
        raise ValidationError("Savings rate must be between 0.0% and 100.0%.")


def validate_retirement_horizon(value) -> None:
    """Validate planning horizon years within [1, 80]."""
    num = _as_finite_float(value, "Retirement horizon")
    if num < 1 or num > 80:
        raise ValidationError("Retirement horizon must be between 1 and 80 years.")
