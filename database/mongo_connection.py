from beanie import init_beanie
from motor.motor_asyncio import AsyncIOMotorClient
from typing import Optional
from pydantic_settings import BaseSettings
from models.events_mongo import EventMongo
from models.users_mongo import UserMongo


class MongoSettings(BaseSettings):
    DATABASE_URL: Optional[str] = None

    async def initialize_database(self):
        client = AsyncIOMotorClient(self.DATABASE_URL)
        await init_beanie(
            database=client.planner,
            document_models=[EventMongo, UserMongo]
        )

    class Config:
        env_file = ".env"