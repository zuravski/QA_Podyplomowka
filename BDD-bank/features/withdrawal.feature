Feature: Cash withdrawal
  As an account holder
  I want to withdraw cash
  So that I can pay for things in cash

Scenario: Successful withdrawal
        Given my account balance is 100 PLN
        When I withdraw 50 PLN
        Then my account balance should be 50 PLN

Scenario: Withdrawal with insufficient funds
        Given my account balance is 100 PLN
        When I withdraw 150 PLN
        Then the error message should be "Insufficient funds"
        And my account balance should be 100 PLN

Scenario: Withdrawal of a non-positive amount is rejected
        Given my account balance is 100 PLN
        When I withdraw 0 PLN
        Then the error message should be "Amount must be positive"
        And my account balance should be 100 PLN