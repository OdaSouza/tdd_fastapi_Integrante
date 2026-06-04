from motor.motor_asyncio import AsyncIOMotorClient
from core.config import settings

class MongoClient:
    def __init__(self) -> None:
        self.client: AsyncIOMotorClient = AsyncIOMotorClient(settings.MONGO_URI)

    def get(self):
        return self.client

db_client = MongoClient()