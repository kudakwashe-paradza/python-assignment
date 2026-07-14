from pydantic import BaseModel
class Course(BaseModel):
    name:str
    code:str
    duration:str
    cost:int
    description:str