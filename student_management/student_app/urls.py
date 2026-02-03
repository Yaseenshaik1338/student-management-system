from django.urls import path
from .views import attendance_list, delete_course, edit_course, mark_attendance, student_list, add_student, edit_student, delete_student
from .views import teacher_list, add_teacher, edit_teacher, delete_teacher
from .views import user_login, user_logout

from .views import (
    student_list, add_student, edit_student, delete_student,
    teacher_list, add_teacher, edit_teacher, delete_teacher,
    course_list, add_course
)

urlpatterns = [
    path('', student_list, name='student_list'),
    path('add/', add_student, name='add_student'),
    path('edit/<int:id>/', edit_student, name='edit_student'),
    path('delete/<int:id>/', delete_student, name='delete_student'),
    path('teachers/', teacher_list, name='teacher_list'),
    path('teachers/add/', add_teacher, name='add_teacher'),
    path('teachers/edit/<int:id>/', edit_teacher, name='edit_teacher'),
    path('teachers/delete/<int:id>/', delete_teacher, name='delete_teacher'),
    path('courses/', course_list, name='course_list'),
    path('courses/add/', add_course, name='add_course'),
    path('attendance/', attendance_list, name='attendance_list'),
    path('attendance/mark/', mark_attendance, name='mark_attendance'),
    path('login/', user_login, name='login'),
    path('logout/', user_logout, name='logout'),
    path('courses/edit/<int:id>/', edit_course, name='edit_course'),
    path('courses/delete/<int:id>/', delete_course, name='delete_course'),


]
