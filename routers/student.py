from fastapi import APIRouter
from schema.student import Student
from repositories.student import (
    add_student,
    get_student,
    get_students,
    update_student,
    delete_student
)


router = APIRouter(prefix="/students",tags =["stuents"])


@router.get("/students")
def list_students():
    students=get_students()
    return students



@router.post("/students")
def register_student(student:Student):
    add_student(student.name,student.age,student.email,student.country,student.id_number)
    return {"message":"Student successfully registered","student":student}

@router.get("/students/{id}")
def student_detail(id:int):
    student=get_student(id)
    return student



@router.put("/students/{id}")
def edit_student(id:int , student:Student):
    existing_student=get_student(id)
    if not existing_student:
        return{"error": "Student not found"}

    update_student(id,student.name,student.age,student.email,student.country,student.id_number)
    return{"message":"Student successfully updated","student":student}





@router.delete("/students/{id}")
def remove_student(id:int):
    existing_student=get_student(id)
    if not existing_student:
        return{"error":"Student not found"}

    delete_student(id)
    return{"message":f"Student with ID {id} has been successfully deleted"}



