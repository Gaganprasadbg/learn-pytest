import pytest

def withdraw(balance, amount):
    if amount > balance:
        raise ValueError("Not enough balance")
    return balance - amount

def test_withdraw_success():
    assert withdraw(500, 200) == 300

def test_withdraw_too_much():
    with pytest.raises(ValueError, match="Not enough balance"):
        withdraw(500, 800)