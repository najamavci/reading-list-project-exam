# Reading List Test Project

This project is a Python-based test project for the **Läslistan** exam assignment.

It includes:

- Backend code for `BookStore` and `FavoriteBooks`
- Unit tests for all required backend methods
- Integration tests for `BookStore` and `FavoriteBooks`
- Cucumber-style BDD tests using **Behave** and **Gherkin**
- Frontend browser automation using **Playwright**
- Page Object Model files for reusable page logic
- User stories in `STORIES.md`
- Theory answers in `ANSWERS.md`
- GitHub Actions CI for running all tests on pushes to `main`


## Tested functionality

### Backend

The backend tests cover:

- Adding a book with `BookStore.addBook(author, title)`
- Rejecting missing author or title
- Trimming author and title input
- Toggling a favorite with `BookStore.toggleFavorite(book_id)`
- Handling unknown book IDs
- Adding a book to `FavoriteBooks`
- Removing a book from `FavoriteBooks`
- Preventing duplicate favorites
- Integration between `BookStore` and `FavoriteBooks`

### Frontend

The BDD tests cover:

- Navigation between Catalog, Add Book, My Books, and Statistics
- Viewing existing catalog books
- Favoriting a book
- Removing a favorite
- Repeated favorite toggling with Scenario Outline
- Adding new books
- Required-field validation for the add book form
- Showing favorite books in My Books
- Statistics view content

## Current status:

- 16 backend tests passing with pytest
- 20 BDD scenarios passing with Behave
- 58 BDD steps passing
- All GitHub Actions CI checks passing

## Project structure

```text
.
├── .github/workflows/ci.yml
├── ANSWERS.md
├── README.md
├── STORIES.md
├── features/
│   ├── add_book.feature
│   ├── catalog.feature
│   ├── environment.py
│   ├── my_books.feature
│   ├── navigation.feature
│   ├── statistics.feature
│   ├── pages/
│   └── steps/
├── requirements.txt
├── pyproject.toml
├── src/reading_list/
└── tests/
```

## Setup

Recommended Python version: 3.12

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
python -m playwright install chromium
```

## Run backend tests

```bash
pytest
```

## Run BDD frontend tests

```bash
behave
```

By default, the frontend tests run headless against:

```text
https://tap-ht25-testverktyg.github.io/exam/
```

To run with a visible browser:

```bash
HEADLESS=false behave
```

To run against another URL:

```bash
BASE_URL="https://example.com" behave
```

## CI

The project includes GitHub Actions in `.github/workflows/ci.yml`.

On every push or pull request to `main`, CI will:

1. Install Python dependencies
2. Install Chromium for Playwright
3. Run backend tests with `pytest`
4. Run frontend BDD tests with `behave`

