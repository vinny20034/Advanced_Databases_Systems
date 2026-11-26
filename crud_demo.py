import os
from pymongo import MongoClient

client = MongoClient(os.environ["MONGO_URI"])
students = client["StudentManagement"]["Students"]

def show(title, docs):
    print(f"\n--- {title} ---")
    for d in docs:
        print(d)

# CREATE
new_student = {
    "student_id": 9999999,
    "full_name": "Demo Student",
    "program": "BIT",
    "course": "Advanced Databases Systems",
    "age": 21,
    "sex": "Male",
    "year": 3,
}
students.insert_one(new_student)
show("CREATE: added Demo Student", students.find({"student_id": 9999999}, {"_id": 0}))

# READ
show("READ: all BIT students", students.find({"program": "BIT"}, {"_id": 0, "full_name": 1, "year": 1}))

# UPDATE
students.update_one({"student_id": 9999999}, {"$set": {"year": 4}})
show("UPDATE: year changed to 4", students.find({"student_id": 9999999}, {"_id": 0}))

# DELETE
students.delete_one({"student_id": 9999999})
print("\n--- DELETE: Demo Student removed ---")
print("Remaining documents:", students.count_documents({}))
