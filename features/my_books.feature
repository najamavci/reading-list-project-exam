Feature: My books
  As a student
  I want to see only books I have selected as favorites
  So that I can focus on the books I plan to read

  Scenario: A favorite book appears in my books
    Given I am viewing the catalog
    When I favorite the book "Ormar på ett plan"
    Then I should see "Ormar på ett plan" in my books

  Scenario: A removed favorite disappears from my books
    Given I am viewing the catalog
    When I click the favorite button for "Ormar på ett plan" 2 times
    Then I should not see "Ormar på ett plan" in my books

  Scenario: My books is empty before any favorite is selected
    Given I am viewing my books
    Then I should see an empty my books message