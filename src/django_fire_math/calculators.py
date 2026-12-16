"""Deterministic closed-form FIRE math helpers for Django applications.

Zero live stock, ETF, or CPI feeds — caller-supplied inputs only.
Educational mathematical modelling only — not personalized financial, investment, or tax advice.
"""

from __future__ import annotations

import math
from typing import Any, Dict, List, Sequence

DISCLAIMER = (
    "Educational mathematical modelling only — not personalized financial, "
    "investment, or tax advice."
)


def _monthly_rate_from_annual(annual_return_percent: float) -> float:
    return (1.0 + annual_return_percent / 100.0) ** (1.0 / 12.0) - 1.0


def real_return_rate(nominal_return_percent: float, inflation_percent: float = 3.0) -> float:
    return (((1.0 + nominal_return_percent / 100.0) / (1.0 + inflation_percent / 100.0)) - 1.0) * 100.0


def fire_number(annual_spend: float, withdrawal_rate_percent: float = 4.0) -> float:
    if annual_spend < 0 or withdrawal_rate_percent <= 0:
        raise ValueError("annual_spend must be >= 0 and withdrawal_rate_percent > 0")
    return float(annual_spend) * (100.0 / float(withdrawal_rate_percent))


def coast_fire_summary_data(
    current_age: float,
    retirement_age: float,
    current_savings: float,
    annual_spend: float,
    annual_return_percent: float = 5.0,
    withdrawal_rate_percent: float = 4.0,
) -> Dict[str, Any]:
    if retirement_age < current_age:
        raise ValueError("retirement_age must be >= current_age")
    years = float(retirement_age - current_age)
    if years > 80:
        raise ValueError("horizon must be <= 80 years")

    fi_target = fire_number(annual_spend, withdrawal_rate_percent)
    growth_factor = (1.0 + annual_return_percent / 100.0) ** years
    coast_target = fi_target / growth_factor
    projected_coast = float(current_savings) * growth_factor
    shortfall = max(0.0, fi_target - projected_coast)

    if shortfall <= 0.0 or years <= 0.0:
        req_monthly = 0.0
    else:
        m_rate = _monthly_rate_from_annual(annual_return_percent)
        total_months = years * 12.0
        if abs(m_rate) < 1e-12:
            req_monthly = shortfall / total_months
        else:
            req_monthly = (shortfall * m_rate) / ((1.0 + m_rate) ** total_months - 1.0)

    return {
        "current_age": current_age,
        "retirement_age": retirement_age,
        "years_to_retirement": years,
        "current_savings": round(float(current_savings), 2),
        "annual_spend": round(float(annual_spend), 2),
        "annual_return_percent": float(annual_return_percent),
        "withdrawal_rate_percent": float(withdrawal_rate_percent),
        "fi_number": round(fi_target, 2),
        "coast_fire_number": round(coast_target, 2),
        "projected_coast_value": round(projected_coast, 2),
        "is_coast_fire": projected_coast >= fi_target - 1e-9,
        "coast_gap_today": round(max(0.0, coast_target - float(current_savings)), 2),
        "required_monthly_contribution": round(req_monthly, 2),
        "disclaimer": DISCLAIMER,
    }


def barista_fire_summary_data(
    annual_expenses: float,
    part_time_income: float,
    annual_healthcare_cost: float = 0.0,
    withdrawal_rate_percent: float = 4.0,
) -> Dict[str, Any]:
    total_expenses = float(annual_expenses) + float(annual_healthcare_cost)
    gap = max(0.0, total_expenses - float(part_time_income))
    multiple = 100.0 / float(withdrawal_rate_percent)
    barista_target = gap * multiple
    full_target = total_expenses * multiple
    reduction = full_target - barista_target
    return {
        "total_expenses": round(total_expenses, 2),
        "annual_gap": round(gap, 2),
        "barista_fire_number": round(barista_target, 2),
        "full_fire_number": round(full_target, 2),
        "portfolio_reduction": round(reduction, 2),
        "percent_reduction": round((reduction / full_target * 100.0) if full_target > 0 else 0.0, 2),
        "disclaimer": DISCLAIMER,
    }


def swr_stress_rows(
    portfolio_value: float,
    rates: Sequence[float] = (3.0, 3.5, 4.0, 4.5, 5.0),
    nominal_return_percent: float = 8.0,
    inflation_percent: float = 3.0,
    years: int = 30,
) -> List[Dict[str, Any]]:
    rows: List[Dict[str, Any]] = []
    for rate in rates[:25]:
        balance = float(portfolio_value)
        withdrawal = balance * (float(rate) / 100.0)
        lasted = years
        survived = True
        for yr in range(1, years + 1):
            w = min(withdrawal, balance)
            balance -= w
            balance += balance * (float(nominal_return_percent) / 100.0)
            if balance <= 0.0:
                lasted = yr
                survived = False
                balance = 0.0
                break
            withdrawal *= 1.0 + float(inflation_percent) / 100.0
        rows.append(
            {
                "rate": float(rate),
                "initial_annual_withdrawal": round(float(portfolio_value) * float(rate) / 100.0, 2),
                "years_lasted": lasted,
                "survived": survived,
                "ending_balance": round(max(0.0, balance), 2),
            }
        )
    return rows
