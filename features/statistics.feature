Feature: Statistics
  As a student
  I want to see statistics about the catalog and my books
  So that I can understand my reading activity

  Scenario Outline: Statistics view shows meaningful counters
    Given I am on the reading list website
    When I open statistics
    Then the statistics page should contain "<statistic>"

    Examples:
      | statistic |
      | böcker    |
      | favoriter |

  Scenario: Statistics shows catalog and favorite counters
    Given I am on the reading list website
    When I open statistics
    Then the statistics counters should be visible