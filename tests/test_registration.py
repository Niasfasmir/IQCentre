import unittest
import os
import src.iqcentre.database
from src.iqcentre.database import init_db
from src.iqcentre.registration import register_student, list_students, register_lecturer, list_lecturers

class TestRegistration(unittest.TestCase):

    def setUp(self):
        # Use a separate test database
        self.test_db = os.path.join(src.iqcentre.database.BASE_DIR, 'test_iqcentre.db')
        # Store original DB_NAME
        self.original_db_name = src.iqcentre.database.DB_NAME
        # Initialize test DB
        init_db(self.test_db)

    def tearDown(self):
        # Restore original DB_NAME
        src.iqcentre.database.DB_NAME = self.original_db_name
        if os.path.exists(self.test_db):
            os.remove(self.test_db)

    def test_student_registration(self):
        success, message = register_student('Test', 'User', 'test@example.com', 'Test Course')
        self.assertTrue(success)
        students = list_students()
        self.assertEqual(len(students), 1)
        self.assertEqual(students[0][1], 'Test')

    def test_lecturer_registration(self):
        success, message = register_lecturer('Prof', 'Test', 'prof@example.com', 'Test Dept')
        self.assertTrue(success)
        lecturers = list_lecturers()
        self.assertEqual(len(lecturers), 1)
        self.assertEqual(lecturers[0][1], 'Prof')

if __name__ == '__main__':
    unittest.main()
