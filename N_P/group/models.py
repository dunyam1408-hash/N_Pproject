from django.db import models

# Create your models here.

class Course(models.Model):
    title = models.CharField(max_length=200)

    def __str__(self):
        return self.title



class Group(models.Model):
    title = models.CharField(max_length=200)
    room = models.CharField(max_length=200)
    count = models.IntegerField()
    description = models.TextField()
    student_count = models.IntegerField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title




class Author(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=200)
    price = models.IntegerField()
    author = models.ForeignKey(Author, on_delete=models.CASCADE)

    def __str__(self):
        return self.title




