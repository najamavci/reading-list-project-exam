Feature: Add new books
  As a student
  I want to add books that are not already in the catalog
  So that my reading list can contain more technical books

  Scenario Outline: Add a valid book
    Given I am viewing the add book form
    When I add a book with author "<author>" and title "<title>"
    Then the book "<title>" should be available in the catalog

    Examples:
      | author        | title                    |
      | Kent Beck     | Test Driven Development  |
      | Sandi Metz    | Practical Object-Oriented Design |

  Scenario Outline: Add button is disabled when required fields are missing
    Given I am viewing the add book form
    When I fill the add book form with title "<title>" and author "<author>"
    Then the add book button should be disabled

  Examples:
    | title          | author    |
    |                |           |
    | Python Testing |           |
    |                | Kent Beck |