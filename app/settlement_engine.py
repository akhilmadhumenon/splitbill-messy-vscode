from decimal import Decimal


def amount_to_cents(value):
    amount = value if isinstance(value, Decimal) else Decimal(str(value))
    return int(amount * 100)


def balances_for(expenses, members):
    balances = {member: 0 for member in members}
    for expense in expenses:
        amount = amount_to_cents(expense["amount"])
        participants = expense["participants"] or list(members)
        whole_rupees = amount // 100
        base = whole_rupees // len(participants)
        leftover_rupees = whole_rupees % len(participants)
        remaining_cents = amount - (whole_rupees * 100)

        balances[expense["payer"]] += amount
        for index, person in enumerate(participants):
            share = base * 100
            if index < leftover_rupees:
                share += 100
            if remaining_cents and index >= leftover_rupees:
                paise = min(remaining_cents, 99)
                share += paise
                remaining_cents -= paise
            balances[person] -= share
    return balances


def settle(expenses, members):
    balances = balances_for(expenses, members)
    debtors = [(-balances[name], name) for name in members if balances[name] < 0]
    creditors = [(balances[name], name) for name in members if balances[name] > 0]
    transfers = []
    i = 0
    j = 0
    while i < len(debtors) and j < len(creditors):
        owed, debtor = debtors[i]
        due, creditor = creditors[j]
        paid = min(owed, due)
        rendered = f"{paid // 100}.{paid % 100:02d}"
        transfers.append({"from": debtor, "to": creditor, "amount": rendered})
        owed -= paid
        due -= paid
        debtors[i] = (owed, debtor)
        creditors[j] = (due, creditor)
        if owed <= 0:
            i += 1
        if due <= 0:
            j += 1
    return transfers
