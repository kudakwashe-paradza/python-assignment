from fastapi import APIRouter
from schema.course import Course
from repositories.course import (
    add_course,
    get_courses,
    get_course,
    update_course,
    delete_course
)



router= APIRouter(prefix="/courses",tags=["courses"])


@router.post("/courses")
def register_course(course:Course):
    add_course(course.name,course.code,course.duration,course.cost,course.description)
    return{"message":"Course registered successfully","course":course}


@router.get("/courses")
def list_courses():
    courses=get_courses()
    return courses



@router.get("/courses/{id}")
def course_details(id:int):
    course=get_course(id)
    return course



@router.put("/courses/{id}")
def edit_course(id:int , course:Course):
    existing_course=get_course(id)
    if not existing_course:
        return{"error": "Course not found"}

    update_course(id,course.name,course.code,course.duration,course.cost,course.description)
    return{"message":"Course successfully updated","course":course}



@router.delete("/courses/{id}")
def remove_course(id:int):
    existing_course=get_course(id)
    if not existing_course:
        return{"error":"Course not found"}

    delete_course(id)
    return{"message":f"Course with ID {id} has been successfully deleted"}
