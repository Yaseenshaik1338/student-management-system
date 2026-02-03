from django.shortcuts import redirect, render
# Create your views here.
from .models import Course, Student, Teacher
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden

# This ensures ONLY ADMINS can access a view.=======
def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.is_superuser:
            return view_func(request, *args, **kwargs)
        return HttpResponseForbidden("You are not allowed to access this page")
    return wrapper

# 
@login_required(login_url='login')
def student_list(request):
    students = Student.objects.all()
    return render(request, 'students.html', {'students': students})

# ============================
@login_required(login_url='login')
@admin_required
def add_student(request):
    if request.method == "POST":
        name = request.POST.get('name')
        roll_no = request.POST.get('roll_no')
        email = request.POST.get('email')
        course = request.POST.get('course')

        Student.objects.create(
            name=name,
            roll_no=roll_no,
            email=email,
            course=course
        )
        return redirect('student_list')

    return render(request, 'add_student.html')
# ===========================
@login_required(login_url='login')
@admin_required
def edit_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == "POST":
        student.name = request.POST.get('name')
        student.roll_no = request.POST.get('roll_no')
        student.email = request.POST.get('email')
        student.course = request.POST.get('course')
        student.save()
        return redirect('student_list')

    return render(request, 'edit_student.html', {'student': student})
# ============================
@login_required(login_url='login')
@admin_required
def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('student_list')
# it is teacher table=================
@login_required(login_url='login')
def teacher_list(request):
    teachers = Teacher.objects.all()
    return render(request, 'teachers.html', {'teachers': teachers})
@login_required(login_url='login')
@admin_required
def add_teacher(request):
    if request.method == "POST":
        Teacher.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            subject=request.POST.get('subject')
        )
        return redirect('teacher_list')
    return render(request, 'add_teacher.html')
@login_required(login_url='login')
@admin_required
def edit_teacher(request, id):
    teacher = Teacher.objects.get(id=id)
    if request.method == "POST":
        teacher.name = request.POST.get('name')
        teacher.email = request.POST.get('email')
        teacher.subject = request.POST.get('subject')
        teacher.save()
        return redirect('teacher_list')
    return render(request, 'edit_teacher.html', {'teacher': teacher})
@login_required(login_url='login')
@admin_required
def delete_teacher(request, id):
    Teacher.objects.get(id=id).delete()
    return redirect('teacher_list')
# it is course_list ==================
@login_required(login_url='login')
def course_list(request):
    courses = Course.objects.all()
    return render(request, 'courses.html', {'courses': courses})
@login_required(login_url='login')
@admin_required
def add_course(request):
    teachers = Teacher.objects.all()
    students = Student.objects.all()

    if request.method == "POST":
        course = Course.objects.create(
            name=request.POST.get('name'),
            teacher=Teacher.objects.get(id=request.POST.get('teacher'))
        )
        course.students.set(request.POST.getlist('students'))
        return redirect('course_list')

    return render(request, 'add_course.html', {
        'teachers': teachers,
        'students': students
    })

@login_required(login_url='login')
@admin_required
def edit_course(request, id):
    course = Course.objects.get(id=id)
    teachers = Teacher.objects.all()
    students = Student.objects.all()

    if request.method == "POST":
        course.name = request.POST.get('name')
        course.teacher = Teacher.objects.get(id=request.POST.get('teacher'))
        course.students.set(request.POST.getlist('students'))
        course.save()
        return redirect('course_list')

    return render(request, 'edit_course.html', {
        'course': course,
        'teachers': teachers,
        'students': students
    })


@login_required(login_url='login')
@admin_required
def delete_course(request, id):
    Course.objects.get(id=id).delete()
    return redirect('course_list')

# It Is a Attendance_list
from .models import Attendance
@login_required(login_url='login')
def attendance_list(request):
    records = Attendance.objects.all()
    return render(request, 'attendance_list.html', {'records': records})

@login_required(login_url='login')
@admin_required
def mark_attendance(request):
    courses = Course.objects.all()
    students = Student.objects.all()

    if request.method == "POST":
        course_id = request.POST.get('course')

        for student in students:
            status = request.POST.get(str(student.id)) == 'on'
            Attendance.objects.create(
                student=student,
                course_id=course_id,
                status=status
            )
        return redirect('attendance_list')

    return render(request, 'mark_attendance.html', {
        'courses': courses,
        'students': students
    })
# ==It is a user_login===========================

def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('student_list')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

    return render(request, 'login.html')
# ==it is log out=============================
def user_logout(request):
    logout(request)
    return redirect('login')
