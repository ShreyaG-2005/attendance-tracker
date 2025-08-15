# views.py
from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, authenticate
from .forms import TeacherSignUpForm, StudentSignUpForm
from django.contrib.auth.decorators import login_required
from .models import Teacher, Student

# Home view with options for Teacher, Student, and Admin
def home(request):
    return render(request, 'home.html')

# Teacher Sign-Up
def teacher_signup(request):
    if request.method == 'POST':
        form = TeacherSignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            teacher = Teacher(user=user, subject=form.cleaned_data['subject'], phone=form.cleaned_data['phone'])
            teacher.save()
            login(request, user)
            return redirect('teacher_dashboard')
    else:
        form = TeacherSignUpForm()
    return render(request, 'signup.html', {'form': form})

# Student Sign-Up (this is the missing view)
def student_signup(request):
    if request.method == 'POST':
        form = StudentSignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            student = Student(user=user, grade=form.cleaned_data['grade'], phone=form.cleaned_data['phone'])
            student.save()
            login(request, user)
            return redirect('student_dashboard')
    else:
        form = StudentSignUpForm()
    return render(request, 'signup.html', {'form': form})

# Teacher Login
def teacher_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('teacher_dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

# Student Login
def student_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('student_dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

# Teacher Dashboard (after login)
"""@login_required
def teacher_dashboard(request):
    teacher = Teacher.objects.get(user=request.user)
    students = Student.objects.all()  # All students for attendance
    return render(request, 'teacher_dashboard.html', {'teacher': teacher, 'students': students})"""

# Student Dashboard (after login)
@login_required
def student_dashboard(request):
    student = Student.objects.get(user=request.user)
    return render(request, 'student_dashboard.html', {'student': student})

# Admin Dashboard (View All Teachers and Students)
"""@login_required
def admin_dashboard(request):
    if not request.user.is_staff:
        return redirect('home')  # Redirect if not admin
    teachers = Teacher.objects.all()
    students = Student.objects.all()
    return render(request, 'admin_dashboard.html', {'teachers': teachers, 'students': students})"""
#new changes
# views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Teacher, Student, Attendance
from .forms import AttendanceForm
from django.utils import timezone

# Teacher Dashboard (with option to mark attendance)
# views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Teacher, Student, Attendance
from .forms import AttendanceForm
from django.utils import timezone
from datetime import datetime


# views.py for teacher's attendance
from django.shortcuts import render, redirect
from .models import Teacher, Student, Attendance
from django.contrib.auth.decorators import login_required
from .forms import AttendanceForm  # This form should be created

@login_required
def teacher_dashboard(request):
    teacher = Teacher.objects.get(user=request.user)
    students = Student.objects.all()  # Fetch students for the teacher to mark attendance

    if request.method == 'POST':
        # Loop through students and mark attendance
        for student in students:
            status = request.POST.get(f'attendance_{student.id}')
            if status:
                status = status == 'present'  # Convert 'present'/'absent' to boolean
                Attendance.objects.create(
                    student=student,
                    teacher=teacher,
                    date=datetime.today().date(),
                    status=status
                )
        return redirect('teacher_dashboard')  # Redirect to avoid resubmitting on refresh

    return render(request, 'teacher_dashboard.html', {'teacher': teacher, 'students': students})

# views.py
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from .forms import AdminPasswordForm

# Admin Dashboard View
def admin_login_view(request):
    # If the user is already logged in as an admin, redirect to dashboard
    if request.user.is_authenticated and request.user.is_staff:
        return redirect('admin_dashboard')  # Redirect to the dashboard if already logged in

    if request.method == 'POST':
        form = AdminPasswordForm(request.POST)
        
        if form.is_valid():
            password = form.cleaned_data['password']
            
            # Check if the password matches the custom admin's password
            # Replace 'admin' with the actual username of your custom admin
            admin_user = User.objects.get(username='admin')  # Get the admin user
            if admin_user.check_password(password):  # Check the password
                request.session['admin_authenticated'] = True  # Set session variable to track admin login
                return redirect('admin_dashboard')  # Redirect to dashboard if password matches
            else:
                form.add_error('password', 'Invalid password! Please try again.')  # Invalid password
    
    else:
        form = AdminPasswordForm()

    return render(request, 'admin_login.html', {'form': form})

# Admin Dashboard View
def admin_dashboard(request):
    # Check if the user is authenticated as an admin
    if not request.session.get('admin_authenticated', False):
        return redirect('admin_login')  # Redirect to login page if not authenticated

    # Fetch all teachers and students (example)
    teachers = Teacher.objects.all()
    students = Student.objects.all()

    return render(request, 'admin_dashboard.html', {'teachers': teachers, 'students': students})
def signup(request):
    if request.method == 'POST':
        role = request.POST.get('role')
        
        if role == 'teacher':
            form = TeacherSignUpForm(request.POST)
            if form.is_valid():
                user = form.save()
                Teacher.objects.create(
                    user=user,
                    subject=form.cleaned_data.get('subject'),  # ✅ safer way to access
                    phone=form.cleaned_data.get('phone')
                )
                login(request, user)
                return redirect('teacher_dashboard')

        elif role == 'student':
            form = StudentSignUpForm(request.POST)
            if form.is_valid():
                user = form.save()
                Student.objects.create(
                    user=user,
                    grade=form.cleaned_data.get('grade'),
                    phone=form.cleaned_data.get('phone')
                )
                login(request, user)
                return redirect('student_dashboard')

        else:
            form = None  # You can render error message if needed
    else:
        form = TeacherSignUpForm()  # Default form

    return render(request, 'signup.html', {'form': form})
