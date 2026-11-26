import os
from pymongo import MongoClient

students = MongoClient(os.environ["MONGO_URI"])["StudentManagement"]["Students"]

# Index: makes lookups by student_id fast and prevents duplicate IDs
students.create_index("student_id", unique=True)
print("Index on student_id created (unique).")

# Aggregation 1: students per program
print("\n--- Students per program ---")
for r in students.aggregate([
    {"$group": {"_id": "$program", "total": {"$sum": 1}}},
    {"$sort": {"total": -1}},
]):
    print(r["_id"], "->", r["total"])

# Aggregation 2: average age per year of study
print("\n--- Average age per year ---")
for r in students.aggregate([
    {"$group": {"_id": "$year", "avg_age": {"$avg": "$age"}}},
    {"$sort": {"_id": 1}},
]):
    print("Year", r["_id"], "->", round(r["avg_age"], 1))

# Query with filter: Cybersecurity students
print("\n--- Cybersecurity students ---")
for d in students.find({"program": "Cybersecurity"}, {"_id": 0, "full_name": 1, "year": 1}):
    print(d)
