# forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Teacher, Student

# Teacher Sign Up Form
class TeacherSignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']

    subject = forms.CharField(max_length=100)
    phone = forms.CharField(max_length=15)

# Student Sign Up Form
class StudentSignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']

    grade = forms.CharField(max_length=10)
    phone = forms.CharField(max_length=15)
#new changes
# forms.py
from django import forms
from .models import Attendance

class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ['status']  # Only status, as the student and teacher are automatically set
# forms.py
from django import forms

class AdminPasswordForm(forms.Form):
    password = forms.CharField(widget=forms.PasswordInput, label="Enter Admin Password")
