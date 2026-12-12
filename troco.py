import os
import re
import sys
from decimal import Decimal


AMOUNT_PATTERN = re.compile(r"\d+(?:[,.]\d{1,2})?\Z")


def parse_amount(value: str) -> Decimal:
    """Converte um valor em reais, aceitando vírgula ou ponto decimal."""
    normalized = value.strip()
    if not AMOUNT_PATTERN.fullmatch(normalized):
        raise ValueError(
            "Informe um valor não negativo com até duas casas decimais, "
            "usando vírgula ou ponto."
        )
    return Decimal(normalized.replace(",", "."))


def format_currency(value: Decimal) -> str:
    return f"R$ {value:.2f}".replace(".", ",")


def format_result(price: Decimal, paid: Decimal, use_color: bool = False) -> str:
    difference = paid - price

    if difference > 0:
        amount = format_currency(difference)
        if use_color:
            amount = f"\033[92m{amount}\033[0m"
        return f"Troco: {amount}"

    if difference == 0:
        return "Pagamento exato. Obrigado pela compra!"

    amount = format_currency(-difference)
    if use_color:
        amount = f"\033[91m{amount}\033[0m"
    return f"Valor que falta pagar: {amount}"


def main() -> int:
    try:
        price = parse_amount(input("Valor do produto (R$): "))
        paid = parse_amount(input("Valor pago (R$): "))
    except ValueError as error:
        print(f"Entrada inválida: {error}")
        return 1

    use_color = sys.stdout.isatty() and "NO_COLOR" not in os.environ
    print(format_result(price, paid, use_color=use_color))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
