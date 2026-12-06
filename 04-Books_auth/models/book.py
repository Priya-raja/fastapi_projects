from typing import TYPE_CHECKING, Optional

from sqlmodel import SQLModel, Field, Relationship

if TYPE_CHECKING:
    from models.user import User


class Book(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(index=True, unique=True)
    author: str = Field(index=True)
    price:int
    is_sold: bool = Field(default=False)


    #Foreign key to the user table
    user_id: int = Field(foreign_key="user.id")
    owner: Optional["User"] = Relationship(back_populates="books")


#requestbody model for creating a book
class BookCreate(SQLModel):
    title: str
    author: str
    price:int
    user_id: int


#response model for returning a book
class BookRead(SQLModel):
    id: int
    title: str
    author: str
    price: int
    is_sold: bool
    user_id: int

class BookUpdate(SQLModel):
    price: Optional[int] = None
    is_sold: Optional[bool] = None  

from models.user import User
Book.model_rebuild()    
