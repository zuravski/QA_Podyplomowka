from behave import given, when, then
from account import Account, InsufficientFunds


@given("my account balance is {balance:d} PLN")
def step_set_balance(context, balance):
    context.account = Account(balance)


@when("I withdraw {amount:d} PLN")
def step_withdraw(context, amount):
    try:
        context.account.withdraw(amount)
        context.error = None
    except (InsufficientFunds, ValueError) as error:
        context.error = error


@then("my account balance should be {balance:d} PLN")
def step_check_balance(context, balance):
    assert context.account.balance == balance


@then('the error message should be "{message}"')
def step_check_error(context, message):
    assert str(context.error) == message