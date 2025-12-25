from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")
db = client["ppe_safety_system"]

workers_collection = db["workers"]
records_collection = db["safety_records"]
