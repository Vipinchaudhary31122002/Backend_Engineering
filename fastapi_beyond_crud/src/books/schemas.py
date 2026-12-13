from pydantic import BaseModel

class Book(BaseModel):
    id: int
    title: str


class BookUpdateModel(BaseModel):
    id: int
    title: str