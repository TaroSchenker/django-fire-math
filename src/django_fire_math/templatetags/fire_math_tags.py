"""Zero-credit-link Django template filters and inclusion tags for FIRE math."""

from django import template

from django_fire_math.calculators import (
    coast_fire_summary_data,
    fire_number,
    real_return_rate,
)

register = template.Library()


@register.filter(name="fire_number")
def fire_number_filter(annual_spend, withdrawal_rate_percent=4.0):
    """Return FI target portfolio for an annual spending amount and SWR (%)."""
    return round(fire_number(float(annual_spend), float(withdrawal_rate_percent)), 2)


@register.filter(name="real_return")
def real_return_filter(nominal_return_percent, inflation_percent=3.0):
    """Return Fisher inflation-adjusted real annual return (%)."""
    return round(real_return_rate(float(nominal_return_percent), float(inflation_percent)), 4)


@register.inclusion_tag("django_fire_math/coast_fire_summary.html")
def coast_fire_summary(
    current_age,
    retirement_age,
    current_savings,
    annual_spend,
    annual_return_percent=5.0,
    withdrawal_rate_percent=4.0,
):
    """Render an offline Coast FIRE summary card with zero outbound links."""
    return {
        "summary": coast_fire_summary_data(
            current_age=float(current_age),
            retirement_age=float(retirement_age),
            current_savings=float(current_savings),
            annual_spend=float(annual_spend),
            annual_return_percent=float(annual_return_percent),
            withdrawal_rate_percent=float(withdrawal_rate_percent),
        )
    }
