from reading_list import Book, FavoriteBooks


def test_add_book_to_favorites_marks_it_as_favorite():
    favorites = FavoriteBooks()
    book = Book(id="1", author="Kent Beck", title="TDD")

    favorites.add(book)

    assert len(favorites) == 1
    assert favorites.all()[0].favorite is True


def test_add_same_book_twice_does_not_create_duplicate():
    favorites = FavoriteBooks()
    book = Book(id="1", author="Kent Beck", title="TDD")

    favorites.add(book)
    favorites.add(book)

    assert len(favorites) == 1


def test_remove_existing_book_from_favorites():
    favorites = FavoriteBooks()
    book = Book(id="1", author="Kent Beck", title="TDD")
    favorites.add(book)

    favorites.remove(book)

    assert len(favorites) == 0
    assert favorites.contains(book) is False


def test_remove_missing_book_is_safe():
    favorites = FavoriteBooks()
    book = Book(id="1", author="Kent Beck", title="TDD")

    favorites.remove(book)

    assert len(favorites) == 0
