import re
from decimal import Decimal, InvalidOperation


AMOUNT_PATTERN = re.compile(r"^[0-9]+\.[0-9]{2}$")


def to_float(value):
    if not isinstance(value, str) or not AMOUNT_PATTERN.fullmatch(value):
        raise ValueError("amount")
    try:
        amount = Decimal(value)
    except InvalidOperation:
        raise ValueError("amount")
    if amount <= 0:
        raise ValueError("amount")
    return amount


def round_rupees(value):
    if isinstance(value, str):
        value = to_float(value)
    elif not isinstance(value, Decimal):
        value = Decimal(str(value))
    return value.quantize(Decimal("0.01"))


def as_money(value):
    if isinstance(value, str):
        value = to_float(value)
    elif not isinstance(value, Decimal):
        value = Decimal(str(value))
    return f"{value.quantize(Decimal('0.01')):.2f}"
