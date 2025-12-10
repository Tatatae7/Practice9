from beanie import Document
from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional


class UserMongo(Document):
    email: EmailStr
    password: str
    events: Optional[List[str]] = Field(default_factory=list)

    class Settings:
        name = "users"

    class Config:
        schema_extra = {
            "example": {
                "email": "fastapi@packt.com",
                "password": "strong!!!",
                "events": []
            }
        }


class UserSignInMongo(BaseModel):
    email: EmailStr
    password: str