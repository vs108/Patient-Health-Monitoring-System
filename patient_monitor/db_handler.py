from pymongo import MongoClient
from config import MONGODB_URI, DB_NAME, COLLECTION_NAME

client = MongoClient(MONGODB_URI)
db = client[DB_NAME]
collection = db[COLLECTION_NAME]

def insert_data(data):
    collection.insert_one(data)

def get_latest_data(limit=20):
    return list(collection.find().sort("timestamp", -1).limit(limit))[::-1]
