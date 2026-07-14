from fastapi import APIRouter
from schema.teacher import Teacher
from repositories.teacher import (
    add_teacher,
    get_teacher,
    get_teachers,
    update_teacher,
    delete_teacher
)


router = APIRouter(prefix="/teachers",tags =["teachers"])


@router.post("/teachers")
def register_teacher(teacher:Teacher):
    add_teacher(teacher.name,teacher.email,teacher.programming_language,teacher.experience_years,teacher.github_username)
    return{"message":"Teacher successfully registered","teacher":teacher}


@router.get("/teachers")
def list_teachers():
    teachers=get_teachers()
    return teachers



@router.get("/teachers/{id}")
def teacher_details(id:int):
    teacher=get_teacher(id)
    return teacher

@router.put("/teachers/{id}")
def edit_teacher(id:int , teacher:Teacher):
    existing_teacher=get_teacher(id)
    if not existing_teacher:
        return{"error": "Teacher not found"}

    update_teacher(id,teacher.name,teacher.email,teacher.programming_language,teacher.experience_years,teacher.github_username)
    return{"message":"Teacher successfully updated","teacher":teacher}





@router.delete("/teachers/{id}")
def remove_teacher(id:int):
    existing_teacher=get_teacher(id)
    if not existing_teacher:
        {"error":"Teacher not found"}
    delete_teacher(id)
    return{"message":f"Teacher with ID {id} has been successfully deleted"}

