from sqlmodel import SQLModel, Field, Relationship
from typing import List, Optional

#Database table

class User(SQLModel, table=True):  # type: ignore[call-arg]
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True, unique=True)
    email: str = Field(index=True, unique=True)
    college: str

    #one user can have many books

    books: list["Book"] = Relationship(back_populates="owner") 



class UserCreate(SQLModel):
    name: str
    email: str
    college: str


#response model for returning a user
class UserRead(SQLModel):
    id: int
    name: str
    email: str
    college: str    

#avoid circular imports
from models.book import Book
User.model_rebuild()