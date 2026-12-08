
import sqlite3
from config.settings import DB_PATH


def get_connection():
    """
    إنشاء اتصال بقاعدة البيانات.
    """
    connection = sqlite3.connect(DB_PATH)

    # السماح بالوصول إلى أعمدة النتائج باستخدام أسمائها
    connection.row_factory = sqlite3.Row

    # تفعيل العلاقات بين الجداول في SQLite
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def initialize_database():
    """
    إنشاء الجداول الأساسية للمشروع إذا لم تكن موجودة.
    """

    connection = get_connection()
    cursor = connection.cursor()

    # جدول الطلاب
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_code TEXT UNIQUE NOT NULL,
            full_name TEXT NOT NULL,
            email TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # جدول البصمات الرقمية للوجوه
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS face_embeddings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            embedding BLOB NOT NULL,
            image_path TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (student_id)
                REFERENCES students(id)
                ON DELETE CASCADE
        )
    """)

    # جدول جلسات المحاضرات
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance_sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_name TEXT NOT NULL,
            session_date DATE NOT NULL,
            start_time TEXT,
            end_time TEXT,
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # جدول سجلات الحضور
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id INTEGER NOT NULL,
            student_id INTEGER NOT NULL,
            status TEXT NOT NULL,
            confidence REAL,
            reviewed INTEGER DEFAULT 0,
            FOREIGN KEY (session_id)
                REFERENCES attendance_sessions(id)
                ON DELETE CASCADE,
            FOREIGN KEY (student_id)
                REFERENCES students(id)
                ON DELETE CASCADE,
            UNIQUE(session_id, student_id)
        )
    """)

    connection.commit()
    connection.close()
