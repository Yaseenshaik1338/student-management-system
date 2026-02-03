from django.db import models

# Create your models student.
class Student(models.Model):
    name= models.CharField(max_length=100)
    roll_no= models.CharField(max_length=20)
    email= models.EmailField()
    course = models.CharField(max_length=50)

    def __str__(self):
        return self.name
# Create your models Teacher
class Teacher(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=100)

    def __str__(self):
        return self.name
# Create your models COURSES
class Course(models.Model):
    name = models.CharField(max_length=100)
    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.SET_NULL,
        null=True,
        related_name='courses'
    )
    students = models.ManyToManyField(
        Student,
        related_name='enrolled_courses'
    )

    def __str__(self):
        return self.name
# CREATE YOUR MODELS Attendance
class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    status = models.BooleanField(default=True)  # Present=True, Absent=False

    def __str__(self):
        return f"{self.student.name} - {self.course.name} - {self.date}"
