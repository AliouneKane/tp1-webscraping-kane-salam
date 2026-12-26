# STEP 1 - schemas: the shape of the data
from pydantic import BaseModel


class BookIn(BaseModel):      # what the client sends
    """Body of POST /books: the book to create."""

    title: str
    author: str
    year: int


class Book(BookIn):           # what the API returns: the same, plus an id
    """A stored book: the same fields as BookIn, plus its id."""

    id: int
