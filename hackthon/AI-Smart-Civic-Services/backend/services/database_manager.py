from backend.config import MONGODB_URI, MONGODB_DB


def get_database_client():
    return {"uri": MONGODB_URI, "database": MONGODB_DB}
