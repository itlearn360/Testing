Feature: Google search
  Scenario: Search for cucumber hooks
    Given I open Google "https://www.google.com/"
    When I search for "cucumber hooks"
    Then Click the google search button