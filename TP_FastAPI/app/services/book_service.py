# STEP 3 - services: the logic. No route and no status code here.
from app.schemas.book import Book, BookIn
from app.utils.text import clean_text

BOOKS: dict = {}     # id -> Book   (our data, in memory)


def reset() -> None:
    """Put back the two starting books. Complete it after step 1."""
    BOOKS.clear()
    BOOKS[1] = Book(id=1, title="Une si longue lettre", author="Mariama Ba", year=1979)
    BOOKS[2] = Book(id=2, title="L'Aventure ambigue", author="Cheikh Hamidou Kane", year=1961)


reset()


def list_books(author: str | None = None) -> list:
    """All books; if author is given, only the books whose author contains it (ignore case)."""
    if author is None:
        return list(BOOKS.values())
    return [b for b in BOOKS.values() if author.lower() in b.author.lower()]


def get_book(book_id: int):
    """The book with this id, or None."""
    return BOOKS.get(book_id)


def add_book(new: BookIn):
    """Clean the title and author, give a new id, store and return the Book.
    Return None if the title already exists (ignore case)."""
    title = clean_text(new.title)
    for b in BOOKS.values():
        if b.title.lower() == title.lower():
            return None
    book_id = max(BOOKS, default=0) + 1
    book = Book(id=book_id, title=title, author=clean_text(new.author), year=new.year)
    BOOKS[book_id] = book
    return book


def delete_book(book_id: int) -> bool:
    """Remove the book. True if it existed, False otherwise."""
    return BOOKS.pop(book_id, None) is not None
