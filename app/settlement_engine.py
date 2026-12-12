from app.currency_utils import as_money, parse_rupees


def balances_for(expenses, members):
    balances = {member: 0 for member in members}
    for expense in expenses:
        amount = parse_rupees(expense["amount"])
        participants = expense["participants"] or list(members)
        base_share, remainder = divmod(amount, len(participants))
        balances[expense["payer"]] += amount
        for index, person in enumerate(participants):
            share = base_share + (1 if index < remainder else 0)
            balances[person] -= share
    return balances


def settle(expenses, members):
    balances = balances_for(expenses, members)
    debtors = [(abs(balances[name]), name) for name in members if balances[name] < 0]
    creditors = [(balances[name], name) for name in members if balances[name] > 0]
    transfers = []
    i = 0
    j = 0
    while i < len(debtors) and j < len(creditors):
        owed, debtor = debtors[i]
        due, creditor = creditors[j]
        paid = min(owed, due)
        transfers.append({"from": debtor, "to": creditor, "amount": as_money(paid)})
        owed -= paid
        due -= paid
        debtors[i] = (owed, debtor)
        creditors[j] = (due, creditor)
        if owed <= 0:
            i += 1
        if due <= 0:
            j += 1
    return transfers
