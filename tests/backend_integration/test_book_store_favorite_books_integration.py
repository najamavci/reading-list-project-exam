from reading_list import BookStore, FavoriteBooks


def test_toggle_favorite_adds_book_to_favorite_books():
    favorites = FavoriteBooks()
    store = BookStore(favorites)
    book = store.addBook("Marijn Haverbeke", "Eloquent JavaScript")

    store.toggleFavorite(book.id)

    assert len(favorites) == 1
    assert favorites.all()[0].id == book.id
    assert favorites.all()[0].favorite is True


def test_toggle_favorite_again_removes_book_from_favorite_books():
    favorites = FavoriteBooks()
    store = BookStore(favorites)
    book = store.addBook("Sandi Metz", "Practical Object-Oriented Design")

    store.toggleFavorite(book.id)
    store.toggleFavorite(book.id)

    assert len(favorites) == 0
    assert store.get(book.id).favorite is False


def test_multiple_books_keep_independent_favorite_state():
    favorites = FavoriteBooks()
    store = BookStore(favorites)
    first = store.addBook("Kent Beck", "TDD")
    second = store.addBook("Robert Martin", "Clean Code")

    store.toggleFavorite(first.id)

    assert store.get(first.id).favorite is True
    assert store.get(second.id).favorite is False
    assert [book.id for book in favorites.all()] == [first.id]
