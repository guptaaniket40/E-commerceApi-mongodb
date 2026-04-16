import os
from mongoengine import connect
from dotenv import load_dotenv

load_dotenv()

def connect_db():
    connect(
        db=os.getenv("MONGO_DB_NAME"),
        host=os.getenv("MONGO_HOST"),
        port=int(os.getenv("MONGO_PORT"))
    )