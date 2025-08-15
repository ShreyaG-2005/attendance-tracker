
from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),  # Home page (landing page)
    
    # Teacher routes
    path('teacher/signup/', views.teacher_signup, name='teacher_signup'),
    path('teacher/login/', views.teacher_login, name='teacher_login'),
    path('teacher/dashboard/', views.teacher_dashboard, name='teacher_dashboard'),
    
    # Student routes
    path('student/signup/', views.student_signup, name='student_signup'),  # Student sign up
    path('student/login/', views.student_login, name='student_login'),
    path('student/dashboard/', views.student_dashboard, name='student_dashboard'),
    
    # Admin routes (ensure only staff/admin can access)
     path('custom-admin/login/', views.admin_login_view, name='admin_login'),  # Custom login page
    path('custom-admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),  # Admin dashboard

    #new changes
    path('teacher/dashboard/', views.teacher_dashboard, name='teacher_dashboard'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    path('signup/', views.signup, name='signup'),
 
]

