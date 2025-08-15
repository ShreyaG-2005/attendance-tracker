# attendance-tracker
Attendance Tracker is a web application built using Django to help manage classroom attendance efficiently. It provides separate interfaces for teachers, students, and admin.
 Attendance Tracker 🎓

## Features

- User authentication for students and teachers
- Teachers can mark and update attendance
- Students can view their cumulative attendance
- Admin dashboard to manage users and data
- Clean dashboard UI

## Tech Stack

- Python
- Django
- HTML & CSS
- SQLite

## Setup Instructions

1. Clone the repository  
   

2. Navigate into the project  
   `cd attendance-tracker`

3. Create virtual environment & activate  


python -m venv env
source env/bin/activate



4. Install dependencies  
`pip install -r requirements.txt`

5. Run migrations  
`python manage.py migrate`

6. Start the development server  
`python manage.py runserver`

7. Visit in browser  
`http://127.0.0.1:8000/`
