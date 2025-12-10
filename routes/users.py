from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import SQLModel, Session, select
from database.connection import get_session
from models.users import User
from typing import List, Optional

user_router = APIRouter(tags=["Users"])
     
class UserUpdate(SQLModel):
    email: Optional[str] = None
    username: Optional[str] = None
    password: Optional[str] = None
    is_active: Optional[bool] = None

@user_router.post("/new")
async def create_user(user: User, session: Session = Depends(get_session)) -> dict:
    session.add(user)
    session.commit()
    session.refresh(user)
    return {"message": "User created successfully", "user_id": user.id}

@user_router.get("/", response_model=List[User])
async def get_all_users(session: Session = Depends(get_session)) -> List[User]:
    statement = select(User)
    users = session.exec(statement).all()
    return users

@user_router.get("/{user_id}", response_model=User)
async def get_user(user_id: int, session: Session = Depends(get_session)) -> User:
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user

@user_router.put("/{user_id}", response_model=User)
async def update_user(user_id: int, user_update: UserUpdate, session: Session = Depends(get_session)) -> User:
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    update_data = user_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(user, field, value)
    
    session.add(user)
    session.commit()
    session.refresh(user)
    return user

@user_router.delete("/{user_id}")
async def delete_user(user_id: int, session: Session = Depends(get_session)) -> dict:
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    session.delete(user)
    session.commit()
    return {"message": "User deleted successfully"}