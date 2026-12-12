import unittest
from decimal import Decimal

from troco import format_result, parse_amount


class ParseAmountTests(unittest.TestCase):
    def test_accepts_comma_and_dot_decimal_separators(self) -> None:
        self.assertEqual(parse_amount(" 12,50 "), Decimal("12.50"))
        self.assertEqual(parse_amount("12.50"), Decimal("12.50"))

    def test_rejects_invalid_or_ambiguous_values(self) -> None:
        for value in ("", "-1,00", "1.234,56", "10,999", "abc", "NaN"):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    parse_amount(value)


class FormatResultTests(unittest.TestCase):
    def test_formats_change_exact_payment_and_remaining_balance(self) -> None:
        self.assertEqual(
            format_result(Decimal("10.00"), Decimal("12.50")),
            "Troco: R$ 2,50",
        )
        self.assertEqual(
            format_result(Decimal("10.00"), Decimal("10.00")),
            "Pagamento exato. Obrigado pela compra!",
        )
        self.assertEqual(
            format_result(Decimal("12.50"), Decimal("10.00")),
            "Valor que falta pagar: R$ 2,50",
        )

    def test_adds_colors_only_when_requested(self) -> None:
        self.assertEqual(
            format_result(Decimal("10.00"), Decimal("12.00"), use_color=True),
            "Troco: \033[92mR$ 2,00\033[0m",
        )


if __name__ == "__main__":
    unittest.main()
