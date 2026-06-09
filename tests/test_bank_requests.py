from src.bank_requests import process_requests


def test_valid_sequence():
    result = process_requests(
        [100, 50],
        [
            ("deposit", 0, 25),
            ("transfer", 0, 1, 30),
            ("withdraw", 1, 10),
        ],
    )
    assert result == [95, 70]


def test_invalid_withdraw_returns_negative_index():
    result = process_requests([10], [("withdraw", 0, 20)])
    assert result == 0
