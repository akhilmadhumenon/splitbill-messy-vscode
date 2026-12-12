import re


RUPEE_AMOUNT = re.compile(r"^[0-9]+\.[0-9]{2}$")


def parse_rupees(value):
    if not isinstance(value, str) or not RUPEE_AMOUNT.fullmatch(value):
        raise ValueError("amount")
    whole, fractional = value.split(".", 1)
    cents = int(whole) * 100 + int(fractional)
    if cents <= 0:
        raise ValueError("amount")
    return cents


def to_float(value):
    cents = parse_rupees(value)
    return cents / 100


def to_cents(value):
    return parse_rupees(value)


def round_rupees(value):
    cents = parse_rupees(value)
    return cents / 100


def as_money(value):
    if isinstance(value, str):
        cents = parse_rupees(value)
    elif isinstance(value, int):
        cents = value
    else:
        cents = int(round(float(value) * 100))
    return f"{cents // 100}.{cents % 100:02d}"
