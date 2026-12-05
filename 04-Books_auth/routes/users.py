from fastapi import Depends, FastAPI, HTTPException, APIRouter
from sqlmodel import Session, select
from database import get_session

from models.user import User, UserCreate, UserRead

router = APIRouter(
    prefix="/users",
    tags=["users"],
    responses={404: {"description": "Not found"}},
)   

@router.post("/", response_model=UserRead)
def register_user(user_data: UserCreate, session: Session = Depends(get_session)):
    """Register a new user."""
    db_user = session.exec(select(User).where(User.email == user.email)).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    new_user = User.from_orm(user)
    session.add(new_user)
    session.commit()
    session.refresh(new_user)
    return new_user

