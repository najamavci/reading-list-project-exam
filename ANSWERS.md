# Theory Answers

## 1. Difference between unit tests, integration tests, regression tests, and performance tests

A unit test checks a small isolated part of the code, usually one method or class, and tries to prove that it behaves correctly by itself.

An integration test checks that several parts work correctly together. In this project, the integration tests verify that `BookStore` and `FavoriteBooks` cooperate correctly when a book is favorited or unfavorited.

A regression test checks that old functionality still works after changes. Most automated tests become regression tests over time, because they protect the project from reintroducing previous bugs.

A performance test checks speed, stability, or resource usage under load. For example, it could measure how quickly the catalog loads when many users or many books exist.

## 2. How TDD works

TDD means Test Driven Development. The workflow is red, green, refactor:

1. Write a failing test for the next small behavior.
2. Run the test and confirm that it fails.
3. Write the smallest amount of production code needed to pass the test.
4. Run the tests again and confirm that they pass.
5. Refactor the code while keeping all tests green.

This makes the requirements clearer and gives fast feedback while developing.

## 3. How BDD differs from TDD

BDD means Behavior Driven Development. It is related to TDD, but it describes behavior from the user's or business perspective. BDD scenarios are often written in Gherkin with `Given`, `When`, and `Then`. TDD usually focuses more on code-level design and small units, while BDD focuses on expected system behavior and shared understanding between developers, testers, and stakeholders.

## 4. Which tests I would choose for a similar frontend and backend

For the backend, I would use unit tests for the domain classes and integration tests for how classes, storage, and APIs work together. This gives fast feedback and catches logic errors early.

For the frontend, I would use BDD end-to-end tests with Playwright and Behave for the most important user flows: navigation, adding books, favoriting books, removing favorites, and statistics. I would also add smaller component tests if the frontend codebase were available, because they are faster and easier to debug than full browser tests.

I would also run regression tests in CI on every push to `main`, and I would add performance tests later if the application started handling more users, larger catalogs, or heavier backend logic.
