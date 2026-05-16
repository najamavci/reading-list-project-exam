import pytest

from reading_list import BookStore


def test_add_book_creates_book_with_author_title_and_unique_id():
    store = BookStore()

    book = store.addBook("Kent Beck", "Test Driven Development")

    assert book.author == "Kent Beck"
    assert book.title == "Test Driven Development"
    assert book.id
    assert book.favorite is False
    assert store.get(book.id) == book


def test_add_book_trims_author_and_title():
    store = BookStore()

    book = store.addBook("  Martin Fowler  ", "  Refactoring  ")

    assert book.author == "Martin Fowler"
    assert book.title == "Refactoring"


@pytest.mark.parametrize("author,title", [("", "Clean Code"), ("Robert Martin", ""), ("  ", "Clean Code"), ("Robert Martin", "  ")])
def test_add_book_rejects_missing_author_or_title(author, title):
    store = BookStore()

    with pytest.raises(ValueError):
        store.addBook(author, title)


def test_toggle_favorite_marks_book_as_favorite():
    store = BookStore()
    book = store.addBook("Gene Kim", "The Phoenix Project")

    updated = store.toggleFavorite(book.id)

    assert updated.favorite is True
    assert store.get(book.id).favorite is True


def test_toggle_favorite_twice_removes_favorite():
    store = BookStore()
    book = store.addBook("Nicole Forsgren", "Accelerate")

    store.toggleFavorite(book.id)
    updated = store.toggleFavorite(book.id)

    assert updated.favorite is False
    assert store.get(book.id).favorite is False


def test_toggle_favorite_unknown_book_raises_key_error():
    store = BookStore()

    with pytest.raises(KeyError):
        store.toggleFavorite("missing-id")
