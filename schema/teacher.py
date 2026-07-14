from pydantic import BaseModel
class Teacher(BaseModel):
    name:str
    email:str
    programming_language:str
    experience_years:int
    github_username:str