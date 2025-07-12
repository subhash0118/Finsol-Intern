from django.db import models

class RegisteredUser(models.Model):
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('faculty', 'Faculty'),
        ('student', 'Student'),
    ]
    
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)  # 🔒 Unique email
    rollnumber = models.CharField(max_length=20, unique=True)  # 🔒 Unique rollnumber
    password = models.CharField(max_length=100)
    role = models.CharField(max_length=20)
    profile_image = models.ImageField(upload_to='profiles/', blank=True, null=True)


    
    def __str__(self):
        return f"{self.name} ({self.role})"
    
    class Meta:
        db_table = 'registered_users'


