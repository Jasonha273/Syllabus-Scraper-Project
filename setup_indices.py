from db import courses_collection

courses_collection.create_index([
    ("course_code",1),("quarter", 1), ("professor.name",1)
    ], 
    unique=True)
