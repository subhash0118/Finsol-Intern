from django.contrib import admin
from .models import RegisteredUser

@admin.register(RegisteredUser)
class RegisteredUserAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'rollnumber') 
    search_fields = ('name', 'email', 'rollnumber')
