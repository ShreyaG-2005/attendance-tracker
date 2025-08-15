from django.db import models
from django.db.models import Count, F

# Models
class Teacher(models.Model):
    user = models.OneToOneField('auth.User', on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.user.username

class Student(models.Model):
    user = models.OneToOneField('auth.User', on_delete=models.CASCADE)
    grade = models.CharField(max_length=10)
    phone = models.CharField(max_length=15)
    attendances = models.DecimalField(max_digits=5, decimal_places=2, default=0.0)  # Attendance percentage

    def __str__(self):
        return self.user.username

    def update_attendance_percentage(self):
        """
        This method calculates the attendance percentage based on the 
        student's attendance records and updates the `attendances` field.
        """
        total_classes = Attendance.objects.filter(student=self).count()
        if total_classes == 0:
            return 0.0  # No attendance records yet
        
        # Count the number of present days
        total_present = Attendance.objects.filter(student=self, status=True).count()
        
        # Calculate attendance percentage
        percentage = (total_present / total_classes) * 100
        self.attendances = round(percentage, 2)
        self.save()

class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.BooleanField(default=False)  # True for present, False for absent

    def __str__(self):
        return f"{self.student.user.username} - {self.date} - {'Present' if self.status else 'Absent'}"

    def save(self, *args, **kwargs):
        """Override save method to update student's attendance percentage whenever attendance is marked"""
        super().save(*args, **kwargs)
        # Update the student's attendance percentage whenever a new attendance record is saved
        self.student.update_attendance_percentage()
