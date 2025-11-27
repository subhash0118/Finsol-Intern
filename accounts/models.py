from django.db import models

class RegisteredUser(models.Model):
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('faculty', 'Faculty'),
        ('student', 'Student'),
    ]

    # Basic fields
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    rollnumber = models.CharField(max_length=20, unique=True)
    password = models.CharField(max_length=100)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')
    profile_image = models.ImageField(upload_to='profiles/', blank=True, null=True)

    # ------- NEW FIELDS FOR CSV DATA -------
    dept = models.CharField(max_length=50, blank=True, null=True)
    sem1_gpa = models.FloatField(blank=True, null=True)
    sem2_gpa = models.FloatField(blank=True, null=True)
    sem3_gpa = models.FloatField(blank=True, null=True)
    sem4_gpa = models.FloatField(blank=True, null=True)
    model_predicted_sem4_gpa = models.FloatField(blank=True, null=True)
    # -----------------------------------------

    def __str__(self):
        return f"{self.name} ({self.role})"

    class Meta:
        db_table = 'registered_users'

from django.db import models

class Student(models.Model):
    StudentID = models.IntegerField(primary_key=True)
    Name = models.CharField(max_length=200)
    Email = models.EmailField()
    RollNumber = models.CharField(max_length=50)
    Role = models.CharField(max_length=50)
    Department = models.CharField(max_length=50)
    Year = models.IntegerField()

    Sem1_GPA = models.FloatField()
    Sem2_GPA = models.FloatField()
    Sem3_GPA = models.FloatField()
    Sem4_GPA = models.FloatField()
    Model_Predicted_Sem4_GPA = models.FloatField()

    def __str__(self):
        return self.Name
