# STEP 4 - routers: the endpoints. Read the request, call the service, choose the status.
from fastapi import APIRouter, HTTPException

from app.schemas.book import Book, BookIn
from app.services import book_service

router = APIRouter(prefix="/books", tags=["books"])


def not_found():
    """Build the 404 error shared by several endpoints. The caller must raise it."""
    return HTTPException(status_code=404, detail="book not found")


@router.get("")                       # example, already done
def list_books(author: str | None = None):
    return book_service.list_books(author)


@router.get("/{book_id}")
def get_book(book_id: int) -> Book:
    """Get one book. Answers 404 if the book does not exist."""
    book = book_service.get_book(book_id)
    if book is None:
        raise not_found()
    return book


@router.post("", status_code=201)
def add_book(new: BookIn) -> Book:
    """Create a book from the JSON body (title, author, year).

    Answers 201 when created, 409 if the title already exists, 422 if the body is invalid.
    """
    book = book_service.add_book(new)
    if book is None:
        raise HTTPException(status_code=409, detail="book already exists")
    return book


@router.delete("/{book_id}", status_code=204)
def delete_book(book_id: int):
    """Delete a book. Answers 204 with no content, or 404 if it does not exist."""
    if not book_service.delete_book(book_id):
        raise not_found()
