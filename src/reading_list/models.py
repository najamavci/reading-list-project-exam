from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List
from uuid import uuid4


@dataclass(frozen=True)
class Book:
    """A single book in the reading list catalog."""

    id: str
    author: str
    title: str
    favorite: bool = False

    def mark_favorite(self, favorite: bool) -> "Book":
        return Book(id=self.id, author=self.author, title=self.title, favorite=favorite)


class FavoriteBooks:
    """Keeps track of the user's favorite books."""

    def __init__(self) -> None:
        self._books: Dict[str, Book] = {}

    def add(self, book: Book) -> None:
        if book.id not in self._books:
            self._books[book.id] = book.mark_favorite(True)

    def remove(self, book: Book) -> None:
        self._books.pop(book.id, None)

    def contains(self, book: Book) -> bool:
        return book.id in self._books

    def all(self) -> List[Book]:
        return list(self._books.values())

    def __len__(self) -> int:
        return len(self._books)

    def __iter__(self) -> Iterable[Book]:
        return iter(self._books.values())


class BookStore:
    """Stores books and coordinates favorite handling."""

    def __init__(self, favorite_books: FavoriteBooks | None = None) -> None:
        self._books: Dict[str, Book] = {}
        self.favorite_books = favorite_books if favorite_books is not None else FavoriteBooks()

    def addBook(self, author: str, title: str) -> Book:  # noqa: N802 - assignment uses camelCase
        clean_author = author.strip()
        clean_title = title.strip()

        if not clean_author:
            raise ValueError("author is required")
        if not clean_title:
            raise ValueError("title is required")

        book = Book(id=str(uuid4()), author=clean_author, title=clean_title)
        self._books[book.id] = book
        return book

    def toggleFavorite(self, book_id: str) -> Book:  # noqa: N802 - assignment uses camelCase
        if book_id not in self._books:
            raise KeyError(f"No book found with id: {book_id}")

        current = self._books[book_id]
        updated = current.mark_favorite(not current.favorite)
        self._books[book_id] = updated

        if updated.favorite:
            self.favorite_books.add(updated)
        else:
            self.favorite_books.remove(updated)

        return updated

    def get(self, book_id: str) -> Book:
        return self._books[book_id]

    def all(self) -> List[Book]:
        return list(self._books.values())
