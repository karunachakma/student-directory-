from django.db import models


class Course(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.title


class Student(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField(unique=True)

    courses = models.ManyToManyField(Course, blank=True)

    def __str__(self):
        return self.name