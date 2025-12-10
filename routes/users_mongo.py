from fastapi import APIRouter, HTTPException, status
from database.mongo_database import DatabaseMongo
from models.users_mongo import UserMongo, UserSignInMongo

user_router_mongo = APIRouter(tags=["User MongoDB"])
user_database_mongo = DatabaseMongo(UserMongo)

# SIGNUP
@user_router_mongo.post("/signup")
async def sign_user_up(user: UserMongo) -> dict:
    user_exist = await UserMongo.find_one(UserMongo.email == user.email)
    if user_exist:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User with email provided exists already."
        )
    await user_database_mongo.save(user)
    return {"message": "User created successfully"}

# SIGNIN
@user_router_mongo.post("/signin")
async def sign_user_in(user: UserSignInMongo) -> dict:
    user_exist = await UserMongo.find_one(UserMongo.email == user.email)
    if not user_exist:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User with email does not exist."
        )
    if user_exist.password == user.password:
        return {"message": "User signed in successfully."}
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid details passed."
    )