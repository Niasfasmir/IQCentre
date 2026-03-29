from src.iqcentre.database import get_db_connection

def register_student(first_name, last_name, email, course):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute('''
            INSERT INTO students (first_name, last_name, email, course)
            VALUES (?, ?, ?, ?)
        ''', (first_name, last_name, email, course))
        conn.commit()
        return True, "Student registered successfully."
    except Exception as e:
        return False, str(e)
    finally:
        conn.close()

def list_students():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM students')
    students = cursor.fetchall()
    conn.close()
    return students

def register_lecturer(first_name, last_name, email, department):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute('''
            INSERT INTO lecturers (first_name, last_name, email, department)
            VALUES (?, ?, ?, ?)
        ''', (first_name, last_name, email, department))
        conn.commit()
        return True, "Lecturer registered successfully."
    except Exception as e:
        return False, str(e)
    finally:
        conn.close()

def list_lecturers():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM lecturers')
    lecturers = cursor.fetchall()
    conn.close()
    return lecturers
