from app.account.models import User
from typing import List
# from beanie import In

async def createUser(name: str, email: str) -> User:
    user = User(name=name, email=email)
    await user.insert()
    return user

async def getAllUsers() -> List[User]:
    users = await User.find_all().to_list()
    return users

async def get_user_by_id(user_id: str) -> User:
    user = await User.get(user_id)
    return user


async def update_user(user_id: str, name: str = None, email: str = None) -> User:
    user = await User.get(user_id)
    if not user:
        return None
    if name:
        user.name = name
    if email:
        user.email = email
    await user.save()
    return user

async def delete_user(user_id: str) -> bool:
    user = await User.get(user_id)
    if not user:
        return False        
    await user.delete()
    return True
