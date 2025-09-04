from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from decouple import config
from app.account.models import User


DB_USER = config("DB_USER")
DB_PASS = config("DB_PASS")
DB_NAME = config("DB_Name")
DB_PORT = config("DB_PORT") 
DB_URL = f"mongodb://{DB_USER}:{DB_PASS}@localhost:{DB_PORT}/{DB_NAME}?authSource=admin"

async def init_db():
    client = AsyncIOMotorClient(DB_URL)
    database = client[DB_NAME]
    await init_beanie(database, document_models=[User])