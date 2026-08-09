import os
from typing import Optional
from pymongo import MongoClient
from pymongo.errors import PyMongoError

from backend.config import MONGODB_URI, MONGODB_DB


_CLIENT: Optional[MongoClient] = None


def connect():
    global _CLIENT
    if _CLIENT is None:
        try:
            _CLIENT = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=5000)
            _CLIENT.admin.command("ping")
        except PyMongoError:
            _CLIENT = None
    return {
        "uri": MONGODB_URI,
        "db": MONGODB_DB,
        "connected": _CLIENT is not None,
    }


def get_database():
    connect()
    if _CLIENT is None:
        return None
    return _CLIENT[MONGODB_DB]
