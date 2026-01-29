from fastapi import FastAPI, HTTPException
import database
import db_operations
from models import Teacher, Student, Grade, Homework, Schedule


database.create_tables()

app = FastAPI()


@app.get("/")
def read_root():
    """
    Returneaza un mesaj "School API_TEST!"
    """
    return {"message": "School API_TEST"}


@app.get("/teachers")
def get_teachers():
    """
        return: teachers_db -> list, returneaza toti profesorii din DB
        params: none, nu accepta parametri
        description: Functia returneaza toti profesorii din DB
    """
    return db_operations.get_all_teachers()


@app.get("/teachers/{teacher_id}")
def get_teacher(teacher_id: int):
    """
        return: teacher -> Teacher, returneaza un profesor din DB
        params: teacher_id -> int, accepta un ID si returneaza profesorul cu acel ID
        description: Functia returneaza un profesor din DB in functie de ID
    """
    teacher = db_operations.get_teacher_by_id(teacher_id)
    if teacher is None:
        raise HTTPException(status_code=404, detail="Profesor negasit")
    return teacher


@app.post("/teachers")
def create_teacher(teacher: Teacher):
    """
        return: message -> str, returneaza un mesaj de succes
        params: teacher -> Teacher, accepta un obiect si il insereaza in DB
        description: Functia primeste un obiect cu parametri (nume, prenume, materie, email). Ulterior elementului i se atribuie un ID in baza, apoi este inserat.
    """
    return db_operations.create_teacher(teacher)


@app.delete("/teachers/{teacher_id}")
def delete_teacher(teacher_id: int):
    """
        return: message -> str, returneaza un mesaj de succes
        params: teacher_id -> int, accepta un ID si sterge profesorul cu acel ID
        description: Functia sterge un profesor din DB in functie de ID
    """
    teacher = db_operations.get_teacher_by_id(teacher_id)
    if teacher is None:
        raise HTTPException(status_code=404, detail="Profesor negasit")
    return db_operations.delete_teacher(teacher_id)


@app.put("/teachers/{teacher_id}")
def update_teacher(teacher_id: int, teacher: Teacher):
    """
        return: message -> str, returneaza un mesaj de succes
        params: teacher_id -> int, accepta un ID si actualizeaza profesorul cu acel ID
        description: Functia actualizeaza un profesor din DB in functie de ID
    """
    existing = db_operations.get_teacher_by_id(teacher_id)
    if existing is None:
        raise HTTPException(status_code=404, detail="Profesor negasit")
    return db_operations.update_teacher(teacher_id, teacher)


@app.get("/students")
def get_students():
    return db_operations.get_all_students()


@app.get("/students/{student_id}")
def get_student(student_id: int):
    student = db_operations.get_student_by_id(student_id)
    if student is None :
        raise HTTPException(status_code=404, detail="Student negasit")
    return student

@app.post("/students")
def create_student(student: Student):
    return db_operations.create_student(student)

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    student = db_operations.get_student_by_id(student_id)
    if student is None:
        raise HTTPException(status_code=404, detail="Student negasit")
    return db_operations.delete_student(student_id)

@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    existing =db_operations.get_student_by_id(student_id)
    if existing is None:
        raise HTTPException(status_code=404, detail="Student negasit")
    return db_operations.update_student(student_id, student)


@app.get("/grades")
def get_grades():
    return db_operations.get_all_grades()


@app.get("/grades/{grade_id}")
def get_grade(grade_id: int):
    grade = db_operations.get_grade_by_id(grade_id)
    if grade is None:
        raise HTTPException(status_code=404, detail="Nota negasita")
    return grade


@app.post("/grades")
def create_grade(grade: Grade):
    return db_operations.create_grade(grade)


@app.put("/grades/{grade_id}")
def update_grade(grade_id: int, grade: Grade):
    existing = db_operations.get_grade_by_id(grade_id)
    if existing is None:
        raise HTTPException(status_code=404, detail="Nota negasita")
    return db_operations.update_grade(grade_id, grade)


@app.delete("/grades/{grade_id}")
def delete_grade(grade_id: int):
    existing = db_operations.get_grade_by_id(grade_id)
    if existing is None:
        raise HTTPException(status_code=404, detail="Nota negasita")
    return db_operations.delete_grade(grade_id)


@app.get("/homework")
def get_homework_list():
    return db_operations.get_all_homework()


@app.get("/homework/{homework_id}")
def get_homework(homework_id: int):
    hw = db_operations.get_homework_by_id(homework_id)
    if hw is None:
        raise HTTPException(status_code=404, detail="Tema negasita")
    return hw


@app.post("/homework")
def create_homework(homework: Homework):
    return db_operations.create_homework(homework)


@app.put("/homework/{homework_id}")
def update_homework(homework_id: int, homework: Homework):
    existing = db_operations.get_homework_by_id(homework_id)
    if existing is None:
        raise HTTPException(status_code=404, detail="Tema negasita")
    return db_operations.update_homework(homework_id, homework)


@app.delete("/homework/{homework_id}")
def delete_homework(homework_id: int):
    existing = db_operations.get_homework_by_id(homework_id)
    if existing is None:
        raise HTTPException(status_code=404, detail="Tema negasita")
    return db_operations.delete_homework(homework_id)


@app.get("/schedule")
def get_schedule_list():
    return db_operations.get_all_schedule()


@app.get("/schedule/{schedule_id}")
def get_schedule(schedule_id: int):
    sch = db_operations.get_schedule_by_id(schedule_id)
    if sch is None:
        raise HTTPException(status_code=404, detail="Program negasit")
    return sch


@app.post("/schedule")
def create_schedule(schedule: Schedule):
    return db_operations.create_schedule(schedule)


@app.put("/schedule/{schedule_id}")
def update_schedule(schedule_id: int, schedule: Schedule):
    existing = db_operations.get_schedule_by_id(schedule_id)
    if existing is None:
        raise HTTPException(status_code=404, detail="Program negasit")
    return db_operations.update_schedule(schedule_id, schedule)


@app.delete("/schedule/{schedule_id}")
def delete_schedule(schedule_id: int):
    existing = db_operations.get_schedule_by_id(schedule_id)
    if existing is None:
        raise HTTPException(status_code=404, detail="Program negasit")
    return db_operations.delete_schedule(schedule_id)
