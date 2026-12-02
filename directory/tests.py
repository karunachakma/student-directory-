from django.test import TestCase
from .models import Student, Course


class DirectoryTest(TestCase):

    def test_course_creation(self):
        course = Course.objects.create(
            title="Python",
            description="Python Programming"
        )

        self.assertEqual(course.title, "Python")

    def test_student_creation(self):
        student = Student.objects.create(
            name="Karuna",
            email="Karuna.chakma.dev@gmail.com"
        )

        self.assertEqual(student.name, "Karuna")
