import asyncio
import os
from dotenv import load_dotenv
from database.mongodb import connect_to_mongo, get_database, close_mongo_connection

load_dotenv()

async def list_users():
    await connect_to_mongo()
    db = get_database()
    users = await db["users"].find().to_list(100)
    print("--- REGISTERED USERS ---")
    if not users:
        print("No users found in database.")
    for user in users:
        print(f"User ID / Username: {user.get('user_id')}")
    print("------------------------")
    await close_mongo_connection()

if __name__ == "__main__":
    asyncio.run(list_users())
