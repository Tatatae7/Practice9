from sqlmodel import SQLModel, Field
from typing import Optional

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(unique=True, index=True)
    username: str
    password: str
    is_active: bool = Field(default=True)

    model_config = {
        "json_schema_extra": {
            "examples": [{
                "email": "user@example.com",
                "username": "john_doe", 
                "password": "securepassword",
                "is_active": True
            }]
        }
    }