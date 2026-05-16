Feature: Catalog book favorites
  As a student
  I want to browse the catalog and mark books as favorites
  So that I can build my personal reading list

  Scenario: View an existing catalog book
    Given I am viewing the catalog
    Then I should see the book "Ormar på ett plan" in the catalog

  Scenario: Favorite a catalog book
    Given I am viewing the catalog
    When I favorite the book "Ormar på ett plan"
    Then I should see "Ormar på ett plan" in my books

  Scenario Outline: Toggle a favorite several times
    Given I am viewing the catalog
    When I click the favorite button for "Ormar på ett plan" <clicks> times
    Then I <visibility> see "Ormar på ett plan" in my books

    Examples:
      | clicks | visibility |
      | 1      | should     |
      | 2      | should not |
      | 3      | should     |
