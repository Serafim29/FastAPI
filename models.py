from pydantic import BaseModel

class Teacher(BaseModel):
    id: int = None
    nume: str
    prenume: str
    materie: str
    email: str

class Student(BaseModel):
    id: int | None = None
    nume: str
    prenume: str
    clasa: int
    teacher_id: int

class Grade(BaseModel):
    id: int | None = None
    student_id: int
    nota: int
    
class Homework(BaseModel):
    id: int | None = None
    teacher_id: int
    descriere: str
    
class Schedule(BaseModel):
    id: int | None = None
    student_id: int
    zi: str
    ora: str