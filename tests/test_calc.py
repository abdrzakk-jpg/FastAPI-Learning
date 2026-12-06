


import pytest
from app.calc import add, BankAccount


## Parametrize
@pytest.mark.parametrize("a, b, expected",[ 
                         (1, 2, 3),# a=1, b=2, expected=3
                         (2, 5, 7),
                         (2, 2, 4),
                         (8,9, 17),
])

# the `pytest` by default pass the `a,b,expected` to the `test_add()`
def test_add(a,b, expected):
    assert add(a,b) == expected


## Fixture's:
@pytest.fixture
def empty_bank_account(): # create an instance of `BankAccount()` with balance=0
    return BankAccount(0)

@pytest.fixture
def bank_account(): # create an instance of `BankAccount()` with balance=100
    return BankAccount(100)

    
    
    
def test_create_bank_account_with_starting_balance(bank_account): ## the param `create_.._amount` will pass by pytest
    assert bank_account.balance == 100
    
def test_a_deposit_from_a_bank_account(empty_bank_account): ##
    empty_bank_account.deposit(100) # apply a deposit
    assert empty_bank_account.balance == 100
    
def test_a_withdraw_from_a_ban_account(bank_account):
    bank_account.withdraw(100) # apply the withdraw
    assert bank_account.balance == 0
    
def test_calc_intrests_from_a_ban_account(bank_account):
    bank_account.calc_intrests()
    assert bank_account.balance == 110
    
    
    
    
## Fixture + Parametrize


@pytest.mark.parametrize("deposited, withdrew, expected",[ 
                         (100, 50, 50),# deposited=1, withdrew=2, expected=3
                         (1000, 500, 500),
                         (102, 30, 72),
                         (10, 3, 7),
])


def test_transaction(empty_bank_account, deposited, withdrew, expected):
    empty_bank_account.deposit(deposited)
    empty_bank_account.withdraw(withdrew)
    
    assert empty_bank_account.balance == expected
    
    


## Fixture + Parametrize + RAISES
@pytest.mark.parametrize("deposited, withdrew, expected",[ 
                         (100, 150, -50),# deposited=1, withdrew=2, expected=3
                         (1000, 3500, -2500),
                         (102, 1230, -1128),
                         (100 , 500, -400),
])
def test_insuffecient_transaction(empty_bank_account, deposited, withdrew, expected):
    empty_bank_account.deposit(deposited)
    
    with pytest.raises(expected_exception=Exception):
        empty_bank_account.withdraw(withdrew) # the line must threw the Exception
        