Feature: Login
  As a user of the practice login page, I want to authenticate with valid or invalid credentials
  So that I receive the appropriate result

  Scenario: Login with valid credentials
    Given the login page is open
    When I log in with valid credentials
    Then I should see the successful login page

  Scenario Outline: Login with invalid credentials
    Given the login page is open
    When I log in with username "<username>" and password "<password>"
    Then I should see the login error "<error>"

    Examples:
      | username       | password          | error                         |
      | IncorrectUser   | Password123       | Your username is invalid!    |
      | student        | incorrectPassword | Your password is invalid!    |
