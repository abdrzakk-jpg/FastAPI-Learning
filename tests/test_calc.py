


import pytest
from app.calc import add, BankAccount


# 
@pytest.mark.parametrize("a, b, expected",[ 
                         (1, 2, 3),# a=1, b=2, expected=3
                         (2, 5, 7),
                         (2, 2, 4),
                         (8,9, 17),
])

# the `pytest` by default pass the `a,b,expected` to the `test_add()`
def test_add(a,b, expected):
    assert add(a,b) == expected
    
    
    
def test_create_bank_account_with_starting_balance():
    bank_account = BankAccount(100)
    assert bank_account.balance == 100
    
def test_a_deposit_from_a_ban_account():
    bank_account = BankAccount(0)
    bank_account.deposit(100) # apply a deposit
    assert bank_account.balance == 100
    
def test_a_withdraw_from_a_ban_account():
    bank_account = BankAccount(100)
    bank_account.withdraw(100) # apply the withdraw
    assert bank_account.balance == 0
    
def test_calc_intrests_from_a_ban_account():
    bank_account = BankAccount(100)
    bank_account.calc_intrests()
    assert bank_account.balance == 110