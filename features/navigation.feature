Feature: Navigation between reading list views
  As a student
  I want to navigate between all main views
  So that I can use the reading list application

  Scenario Outline: Open a main view from navigation
    Given I am on the reading list website
    When I navigate to "<view>"
    Then I should see the "<view>" view

    Examples:
      | view          |
      | Katalog       |
      | Lägg till bok |
      | Mina böcker   |
      | Statistik     |
