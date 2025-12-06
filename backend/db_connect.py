from pymongo import MongoClient

def add_db():
    client = MongoClient("mongodb://localhost:27017/")
    db = client["Myfristdatabase"]
    return db

