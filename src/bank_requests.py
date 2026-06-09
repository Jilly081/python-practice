"""Process simple bank requests and return balances or first invalid index."""

from typing import Union


def process_requests(
    initial_balances: list[int],
    requests: list[tuple[str, ...]],
) -> Union[list[int], int]:
    balances = initial_balances[:]

    for index, request in enumerate(requests):
        op = request[0]

        if op == "deposit":
            _, account, amount = request
            if not _valid_account(account, balances) or amount <= 0:
                return -index
            balances[account] += amount

        elif op == "withdraw":
            _, account, amount = request
            if not _valid_account(account, balances) or amount <= 0:
                return -index
            if balances[account] < amount:
                return -index
            balances[account] -= amount

        elif op == "transfer":
            _, from_account, to_account, amount = request
            if (
                not _valid_account(from_account, balances)
                or not _valid_account(to_account, balances)
                or amount <= 0
                or from_account == to_account
            ):
                return -index
            if balances[from_account] < amount:
                return -index
            balances[from_account] -= amount
            balances[to_account] += amount

        else:
            return -index

    return balances


def _valid_account(account: int, balances: list[int]) -> bool:
    return 0 <= account < len(balances)
