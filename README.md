# django-fire-math

Reusable offline Django app providing deterministic **Coast FIRE**, **Barista FIRE**, and **Safe Withdrawal Rate (SWR)** calculators, form/model validators, and zero-credit-link template tags.

Published by [UngrindFi](https://ungrindfi.com/) ([methodology](https://ungrindfi.com/methodology)).

> **Disclaimer:** Educational mathematical modelling only — not personalized financial, investment, or tax advice. Runs 100% locally on caller-supplied inputs with zero external stock, ETF, or CPI feeds and injects zero outbound links into rendered templates.

## Installation

```bash
pip install django-fire-math
```

Add `"django_fire_math"` to `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    ...,
    "django_fire_math",
]
```

## Validators

```python
from django import forms
from django_fire_math.validators import (
    validate_expected_return,
    validate_inflation_rate,
    validate_retirement_horizon,
    validate_savings_rate,
    validate_withdrawal_rate,
)

class FirePlanForm(forms.Form):
    withdrawal_rate = forms.FloatField(validators=[validate_withdrawal_rate])
    expected_return = forms.FloatField(validators=[validate_expected_return])
    inflation_rate = forms.FloatField(validators=[validate_inflation_rate])
    savings_rate = forms.FloatField(validators=[validate_savings_rate])
    horizon_years = forms.IntegerField(validators=[validate_retirement_horizon])
```

## Template Tags & Filters (Zero Frontend Credit Links)

```django
{% load fire_math_tags %}

<p>FI Target: ${{ 50000|fire_number:4 }}</p>
<p>Real Return: {{ 8|real_return:3 }}%</p>

{% coast_fire_summary current_age=30 retirement_age=65 current_savings=100000 annual_spend=50000 annual_return_percent=5 withdrawal_rate_percent=4 %}
```

## License

MIT — see [LICENSE](LICENSE).
