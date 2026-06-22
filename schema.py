from datetime import datetime, timezone

def create_course_document(
    course_id,
    course_name,
    quarter,
    year,
    instructor,
    professor_email=None,
    professor_phone=None,
    textbook=None,
    syllabus_url=None,
    grading_policy=None,
    source_url=None,
):
    return{
        "course_id": course_id,
        "course_name": course_name,
        "quarter": quarter,
        "year": year,
        "professor":{
            "name": instructor,
            "email": professor_email,
            "phone": professor_phone
        },
        "syllabus url": syllabus_url,
        "textbook": textbook,
        "grading_policy": grading_policy,
        "source_url": source_url,
        "created_at": datetime.now(timezone.utc).isoformat()
    }