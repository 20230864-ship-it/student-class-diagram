import unittest

from student import Student


class TestStudent(unittest.TestCase):
    def setUp(self):
        self.student = Student("S001", "Test Student", "Computer Engineering")

    def test_enroll(self):
        self.assertTrue(self.student.enroll("CSE101"))
        self.assertFalse(self.student.enroll("CSE101"))
        self.assertIn("Courses: CSE101", self.student.summary().splitlines())

    def test_update_gpa_valid(self):
        self.student.update_gpa(3.65)
        self.assertIn("GPA: 3.65", self.student.summary().splitlines())

    def test_update_gpa_invalid(self):
        self.student.update_gpa(3.65)

        with self.assertRaises(ValueError):
            self.student.update_gpa(4.50)

        self.assertIn("GPA: 3.65", self.student.summary().splitlines())

    def test_qualifies_for_honors_boundary(self):
        self.student.update_gpa(3.50)
        self.assertTrue(self.student.qualifies_for_honors())

        self.student.update_gpa(3.49)
        self.assertFalse(self.student.qualifies_for_honors())

    def test_withdraw(self):
        self.assertTrue(self.student.enroll("CSE101"))
        self.assertTrue(self.student.withdraw("CSE101"))
        self.assertIn("Courses: None", self.student.summary().splitlines())


if __name__ == "__main__":
    unittest.main()
