
import sqlite3
from config.settings import DB_PATH


def add_student(student_code, full_name, email=None):
    """
    إضافة طالب جديد إلى قاعدة البيانات.
    """

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO students (student_code, full_name, email)
            VALUES (?, ?, ?)
        """, (student_code, full_name, email))

        connection.commit()

        student_id = cursor.lastrowid

        print(f"Student added successfully! ID: {student_id}")
        return student_id

    except sqlite3.IntegrityError:
        print("Error: Student code already exists!")
        return None

    finally:
        connection.close()


def get_student(student_code):
    """
    البحث عن طالب باستخدام الكود الجامعي.
    """

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, student_code, full_name, email
        FROM students
        WHERE student_code = ?
    """, (student_code,))

    student = cursor.fetchone()
    connection.close()

    return student
