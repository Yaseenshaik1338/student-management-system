# from django.contrib import admin
# from .models import Course, Student, Teacher

# admin.site.register(Student)
# admin.site.register(Teacher)
# admin.site.register(Course)
# ==============================================
# i use another one another form ==============================
# ✅ Why this works

# @admin.register() ensures single registration

# No duplicate calls

# Cleaner, professional style
from django.contrib import admin
from .models import Attendance, Student, Teacher, Course

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'roll_no', 'email', 'course')

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject')

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('name', 'teacher')
    
admin.site.register(Attendance)