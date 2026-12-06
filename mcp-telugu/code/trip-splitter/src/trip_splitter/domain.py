"""Pure business logic: no MCP, no database. Easy to unit-test."""
from dataclasses import dataclass, field
from datetime import date


@dataclass
class Expense:
    id: str
    description: str
    amount: float               # always in the trip's base currency
    paid_by: str
    split_between: list[str]
    created_on: str = field(default_factory=lambda: date.today().isoformat())


def split_equally(amount: float, members: list[str]) -> dict[str, float]:
    """Split an amount equally. The last person absorbs the rounding cents."""
    share = round(amount / len(members), 2)
    shares = {m: share for m in members}
    shares[members[-1]] = round(amount - share * (len(members) - 1), 2)
    return shares


def is_duplicate(existing: list[Expense], description: str, amount: float, paid_by: str) -> bool:
    """Same description, same amount and same payer = probably entered twice."""
    return any(
        e.description.lower() == description.lower()
        and abs(e.amount - amount) < 0.01
        and e.paid_by == paid_by
        for e in existing
    )


def balances(members: list[str], expenses: list[Expense]) -> dict[str, float]:
    """Net position per person: positive = should receive, negative = owes."""
    net = {m: 0.0 for m in members}
    for e in expenses:
        net[e.paid_by] += e.amount
        for member, share in split_equally(e.amount, e.split_between).items():
            net[member] -= share
    return {m: round(v, 2) for m, v in net.items()}


def settle_up(net: dict[str, float]) -> list[tuple[str, str, float]]:
    """Fewest payments (greedy): biggest debtor pays biggest creditor."""
    debtors = sorted(([m, -v] for m, v in net.items() if v < -0.005), key=lambda x: -x[1])
    creditors = sorted(([m, v] for m, v in net.items() if v > 0.005), key=lambda x: -x[1])
    payments, i, j = [], 0, 0
    while i < len(debtors) and j < len(creditors):
        pay = round(min(debtors[i][1], creditors[j][1]), 2)
        payments.append((debtors[i][0], creditors[j][0], pay))
        debtors[i][1] -= pay
        creditors[j][1] -= pay
        if debtors[i][1] < 0.005:
            i += 1
        if creditors[j][1] < 0.005:
            j += 1
    return payments
