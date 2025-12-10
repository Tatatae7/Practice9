from beanie import Document
from typing import List
from pydantic import BaseModel, Field


class EventMongo(Document):
    title: str
    image: str
    description: str
    tags: List[str] = Field(default_factory=list)
    location: str

    class Settings:
        name = "events"

    class Config:
        schema_extra = {
            "example": {
                "title": "FastAPI Book Launch",
                "image": "https://linktomyimage.com/image.png",
                "description": "We will be discussing the contents of the FastAPI book in this event. Ensure to come with your own copy to win gifts!",
                "tags": ["python", "fastapi", "book", "launch"],
                "location": "Google Meet"
            }
        }


class EventUpdateMongo(BaseModel):
    title: str = None
    image: str = None
    description: str = None
    tags: List[str] = None
    location: str = None