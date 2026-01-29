from database import get_db_connection, row_to_dict, close_db_connection
from models import Teacher, Student, Grade, Homework, Schedule

def get_all_teachers():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM teachers")
    rows = cursor.fetchall()
    close_db_connection(conn)

    return [row_to_dict(row) for row in rows]

def get_teacher_by_id(teacher_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM teachers WHERE id = ?", (teacher_id,))
    row = cursor.fetchone()
    close_db_connection(conn)
    return row_to_dict(row)

def create_teacher(teacher: Teacher):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO teachers (nume, prenume, materie, email) VALUES (?, ?, ?, ?)", (teacher.nume, teacher.prenume, teacher.materie, teacher.email))
    conn.commit()
    last_id = cursor.lastrowid
    close_db_connection(conn)
    return {"message": f"Profesor creat cu succes cu id {last_id}"}

def delete_teacher(teacher_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM teachers WHERE id = ?", (teacher_id,))
    conn.commit()
    close_db_connection(conn)
    return {"message": f"Profesor sters cu succes cu id {teacher_id}"}

def update_teacher(teacher_id: int, teacher: Teacher):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE teachers SET nume = ?, prenume = ?, materie = ?, email = ? WHERE id = ?", (teacher.nume, teacher.prenume, teacher.materie, teacher.email, teacher_id))
    conn.commit()
    close_db_connection(conn)
    return {"message": f"Profesor actualizat cu succes cu id {teacher_id}"}



def get_all_students():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    close_db_connection(conn)
    
    return [row_to_dict(row) for row in rows]


def get_student_by_id(student_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
    row = cursor.fetchone()
    close_db_connection(conn)
    return row_to_dict(row)

def create_student(student: Student):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO students (nume, prenume, clasa, teacher_id) VALUES (?, ?, ?, ?)",
        (student.nume, student.prenume, student.clasa, student.teacher_id),
    )
    conn.commit()
    last_id= cursor.lastrowid
    close_db_connection(conn)
    return {"message": f"Student creat cu succes{last_id}"}    

def delete_student(student_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    close_db_connection(conn)
    return {"message:", f"Student sters cu succes cu id {student_id}"}

def update_student(student_id: int, student: Student):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE students SET nume = ?, prenume = ?, clasa = ?, teacher_id = ? WHERE id = ?",
        (student.nume, student.prenume, student.clasa, student.teacher_id, student_id),
    )
    conn.commit()
    close_db_connection(conn)
    return {"message": f"Student actualizat cu succes cu id {student_id}"}



def get_all_grades():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM grades")
    rows = cursor.fetchall()
    close_db_connection(conn)
    return [row_to_dict(row) for row in rows]


def get_grade_by_id(grade_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM grades WHERE id = ?", (grade_id,))
    row = cursor.fetchone()
    close_db_connection(conn)
    return row_to_dict(row)


def create_grade(grade: Grade):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO grades (student_id, nota) VALUES (?, ?)",
        (grade.student_id, grade.nota),
    )
    conn.commit()
    last_id = cursor.lastrowid
    close_db_connection(conn)
    return {"message": f"Nota creata cu succes cu id {last_id}"}


def update_grade(grade_id: int, grade: Grade):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE grades SET student_id = ?, nota = ? WHERE id = ?",
        (grade.student_id, grade.nota, grade_id),
    )
    conn.commit()
    close_db_connection(conn)
    return {"message": f"Nota actualizata cu succes cu id {grade_id}"}


def delete_grade(grade_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM grades WHERE id = ?", (grade_id,))
    conn.commit()
    close_db_connection(conn)
    return {"message": f"Nota stearsa cu succes cu id {grade_id}"}



def get_all_homework():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM homework")
    rows = cursor.fetchall()
    close_db_connection(conn)
    return [row_to_dict(row) for row in rows]


def get_homework_by_id(homework_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM homework WHERE id = ?", (homework_id,))
    row = cursor.fetchone()
    close_db_connection(conn)
    return row_to_dict(row)


def create_homework(homework: Homework):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO homework (teacher_id, descriere) VALUES (?, ?)",
        (homework.teacher_id, homework.descriere),
    )
    conn.commit()
    last_id = cursor.lastrowid
    close_db_connection(conn)
    return {"message": f"Tema creata cu succes cu id {last_id}"}


def update_homework(homework_id: int, homework: Homework):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE homework SET teacher_id = ?, descriere = ? WHERE id = ?",
        (homework.teacher_id, homework.descriere, homework_id),
    )
    conn.commit()
    close_db_connection(conn)
    return {"message": f"Tema actualizata cu succes cu id {homework_id}"}


def delete_homework(homework_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM homework WHERE id = ?", (homework_id,))
    conn.commit()
    close_db_connection(conn)
    return {"message": f"Tema stearsa cu succes cu id {homework_id}"}



def get_all_schedule():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM schedule")
    rows = cursor.fetchall()
    close_db_connection(conn)
    return [row_to_dict(row) for row in rows]


def get_schedule_by_id(schedule_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM schedule WHERE id = ?", (schedule_id,))
    row = cursor.fetchone()
    close_db_connection(conn)
    return row_to_dict(row)


def create_schedule(schedule: Schedule):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO schedule (student_id, zi, ora) VALUES (?, ?, ?)",
        (schedule.student_id, schedule.zi, schedule.ora),
    )
    conn.commit()
    last_id = cursor.lastrowid
    close_db_connection(conn)
    return {"message": f"Program creat cu succes cu id {last_id}"}


def update_schedule(schedule_id: int, schedule: Schedule):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE schedule SET student_id = ?, zi = ?, ora = ? WHERE id = ?",
        (schedule.student_id, schedule.zi, schedule.ora, schedule_id),
    )
    conn.commit()
    close_db_connection(conn)
    return {"message": f"Program actualizat cu succes cu id {schedule_id}"}


def delete_schedule(schedule_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM schedule WHERE id = ?", (schedule_id,))
    conn.commit()
    close_db_connection(conn)
    return {"message": f"Program sters cu succes cu id {schedule_id}"}