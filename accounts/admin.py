# mypro/accounts/admin.py
from django.contrib import admin
from .models import RegisteredUser

@admin.register(RegisteredUser)
class RegisteredUserAdmin(admin.ModelAdmin):
    list_display = ("name", "rollnumber", "email", "role", "dept", "sem3_gpa", "sem4_gpa")
    search_fields = ("name", "rollnumber", "email", "dept")
