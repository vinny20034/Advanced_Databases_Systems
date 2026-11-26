import os
from pymongo import MongoClient
from pymongo.errors import WriteError

db = MongoClient(os.environ["MONGO_URI"])["StudentManagement"]
students = db["Students"]

# 1. Fix inconsistent field names (one rename per update)
renames = {"name ": "full_name", "name": "full_name",
           "studdednt_id": "student_id", "age ": "age"}
for old, new in renames.items():
    r = students.update_many({old: {"$exists": True}}, {"$rename": {old: new}})
    print(f"Renamed '{old}' -> '{new}': {r.modified_count} document(s)")

# 2. Standardise course and sex values
for d in students.find():
    fixes = {}
    if "course" in d:
        fixes["course"] = "Advanced Databases Systems"
    if "sex" in d:
        fixes["sex"] = d["sex"].strip().capitalize()
    if fixes:
        students.update_one({"_id": d["_id"]}, {"$set": fixes})
print("Course and sex values standardised.")

# 3. Add schema validation
num = ["int", "long"]
schema = {"$jsonSchema": {
    "bsonType": "object",
    "required": ["student_id", "full_name", "program", "course", "age", "year"],
    "properties": {
        "student_id": {"bsonType": num},
        "full_name": {"bsonType": "string"},
        "program": {"enum": ["BIT", "BCS", "Cybersecurity", "Software Engineering"]},
        "age": {"bsonType": num, "minimum": 16, "maximum": 100},
        "sex": {"enum": ["Male", "Female"]},
        "year": {"bsonType": num, "minimum": 1, "maximum": 4},
    }}}
db.command("collMod", "Students", validator=schema, validationLevel="moderate", validationAction="error")
print("Validation rules applied.")

# 4. Prove it works: try inserting bad data
try:
    students.insert_one({"student_id": "abc", "full_name": "Bad Record", "year": 9})
    print("ERROR: bad record was accepted")
except WriteError:
    print("Bad record REJECTED by validation.")

print("Total documents:", students.count_documents({}))
