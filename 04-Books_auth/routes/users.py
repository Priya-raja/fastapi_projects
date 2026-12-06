from fastapi import Depends, FastAPI, HTTPException, APIRouter
from sqlmodel import Session, select
from database import get_session
from auth import verify_api_key

from models.user import User, UserCreate, UserRead

router = APIRouter(
    prefix="/users",
    tags=["users"],
    responses={404: {"description": "Not found"}},
)   

@router.post("/", response_model=UserRead)
def register_user(user_data: UserCreate, 
                  session: Session = Depends(get_session),
                  api_key: str = Depends(verify_api_key)
                  ):
    """Register a new user."""
    db_user = session.exec(
        select(User).where(User.email == user_data.email)
    ).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    user = User.model_validate(user_data)
    session.add(user)
    session.commit()
    session.refresh(user)
    return user

@router.get("/", response_model=list[UserRead])
def list_users(session: Session = Depends(get_session),
               ):
    """List all users."""
    users = session.exec(select(User)).all()
    return users    