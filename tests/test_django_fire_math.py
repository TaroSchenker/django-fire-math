import math
from django.core.exceptions import ValidationError
from django.template import Context, Template
from django.test import SimpleTestCase

from django_fire_math.calculators import (
    DISCLAIMER,
    barista_fire_summary_data,
    coast_fire_summary_data,
    swr_stress_rows,
)
from django_fire_math.validators import (
    validate_expected_return,
    validate_inflation_rate,
    validate_retirement_horizon,
    validate_savings_rate,
    validate_withdrawal_rate,
)


class TestDjangoFireMath(SimpleTestCase):
    def test_validators_accept_valid_bounds(self):
        validate_withdrawal_rate(4.0)
        validate_expected_return(5.0)
        validate_inflation_rate(3.0)
        validate_savings_rate(35.0)
        validate_retirement_horizon(35)

    def test_validators_reject_invalid_values(self):
        with self.assertRaises(ValidationError):
            validate_withdrawal_rate(0.1)
        with self.assertRaises(ValidationError):
            validate_withdrawal_rate(float("nan"))
        with self.assertRaises(ValidationError):
            validate_expected_return(45.0)
        with self.assertRaises(ValidationError):
            validate_inflation_rate(25.0)
        with self.assertRaises(ValidationError):
            validate_savings_rate(105.0)
        with self.assertRaises(ValidationError):
            validate_retirement_horizon(95)

    def test_coast_and_barista_golden_parity(self):
        coast = coast_fire_summary_data(30, 65, 100_000, 50_000, 5.0, 4.0)
        self.assertEqual(coast["fi_number"], 1_250_000.0)
        self.assertEqual(coast["coast_fire_number"], 226_612.86)
        self.assertEqual(coast["projected_coast_value"], 551_601.54)
        self.assertEqual(coast["required_monthly_contribution"], 630.06)
        self.assertEqual(coast["disclaimer"], DISCLAIMER)

        barista = barista_fire_summary_data(50_000, 20_000)
        self.assertEqual(barista["barista_fire_number"], 750_000.0)
        self.assertEqual(barista["percent_reduction"], 40.0)

    def test_swr_stress_rows_parity(self):
        rows = swr_stress_rows(1_000_000, rates=(3.5, 4.0, 4.5), nominal_return_percent=8.0, inflation_percent=3.0, years=30)
        self.assertEqual(len(rows), 3)
        self.assertEqual(rows[1]["ending_balance"], 3_465_676.11)
        self.assertTrue(rows[1]["survived"])

    def test_template_filters(self):
        tpl = Template("{% load fire_math_tags %}{{ 50000|fire_number:4 }}|{{ 8|real_return:3 }}")
        rendered = tpl.render(Context({}))
        self.assertEqual(rendered, "1250000.0|4.8544")

    def test_coast_fire_summary_tag_zero_credit_links(self):
        tpl = Template(
            "{% load fire_math_tags %}"
            "{% coast_fire_summary 30 65 100000 50000 5 4 %}"
        )
        html = tpl.render(Context({}))
        self.assertIn("Coast FIRE Summary", html)
        self.assertIn("226612.86", html)
        self.assertIn("630.06", html)
        self.assertIn(DISCLAIMER, html)
        # Hard rule: zero frontend credit links (0 <a> tags and 0 http(s)://)
        self.assertNotIn("<a", html.lower())
        self.assertNotIn("http://", html.lower())
        self.assertNotIn("https://", html.lower())
