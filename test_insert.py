from db import courses_collection

sample_course = {
    "course_id": "CS110",
    "course_name": "Software Engineering",
    "quarter": "Fall",
    "year": 2015,
    "professor": {
        "name": "Gregory Kesden",
        "email": "gkesden@eng.ucsd.edu",
        "phone": "858-534-3854",
    },
    "syllabus_url": "https://cseweb.ucsd.edu/classes/fa15/cse110-b/index/syllabus_index.html",
    "textbook": "Head First: Software Development; Pilone and Miles, O'Reilly; 2008.",
    "grading_policy": "https://cseweb.ucsd.edu/classes/fa15/cse110-b/index/syllabus_index.html",
}

result = courses_collection.insert_one(sample_course)
print(f"Inserted document with ID: {result.inserted_id}")