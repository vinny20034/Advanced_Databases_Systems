import os
from pymongo import MongoClient
from bson.json_util import dumps

students = MongoClient(os.environ["MONGO_URI"])["StudentManagement"]["Students"]
with open("students_sample_data.json", "w") as f:
    f.write(dumps(list(students.find()), indent=2))
print("Exported", students.count_documents({}), "documents to students_sample_data.json")
