from beanie import Document
from pydantic import BaseModel, EmailStr, Field

class User(Document):
    name: str = Field(..., min_length=2, max_length=50)
    email: EmailStr = Field(..., unique=True,max_length=255)

    class Settings:
        name = "users"
