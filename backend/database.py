from motor.motor_asyncio import AsyncIOMotorClient
import os
from functools import lru_cache

# Global database client
_db_client = None
_database = None

def get_database():
    """
    Get the database instance.
    """
    global _db_client, _database
    
    if _database is None:
        # URL MongoDB locale (sur ton Mac)
        mongo_url = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')
        
        # Nom de la base qu'on a restaurée avec mongorestore
        db_name = os.environ.get('DB_NAME', 'test_database')

        _db_client = AsyncIOMotorClient(mongo_url)
        _database = _db_client[db_name]
    
    return _database

class DatabaseProxy:
    """Lazy database proxy that initializes on first access"""
    def __getattr__(self, name):
        return getattr(get_database(), name)

# Create a db instance for easy import
db = DatabaseProxy()

def close_database():
    """
    Close the database connection.
    """
    global _db_client
    if _db_client:
        _db_client.close()
