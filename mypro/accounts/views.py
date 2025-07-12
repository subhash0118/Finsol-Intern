from django.shortcuts import render, redirect, get_object_or_404
from .models import RegisteredUser
from django.contrib import messages
import os

def home_view(request):
    return render(request, 'accounts/home.html')

def register_view(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        rollnumber = request.POST['rollnumber']
        password = request.POST['password']
        confirmPassword = request.POST['confirmPassword']
        role = request.POST['role']

        if RegisteredUser.objects.filter(email=email).exists():
            return render(request, 'accounts/register.html', {'error': 'Email already registered'})

        if password != confirmPassword:
            return render(request, 'accounts/register.html', {'error': 'Passwords do not match'})

        RegisteredUser.objects.create(
            name=name,
            email=email,
            rollnumber=rollnumber,
            password=password,
            role=role
        )
        return redirect('login')
    return render(request, 'accounts/register.html')

def login_view(request):
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']

        try:
            user = RegisteredUser.objects.get(email=email, password=password)

            # Set session data
            request.session['user_email'] = user.email
            request.session['user_name'] = user.name
            request.session['user_role'] = user.role

            # ✅ Instead of redirect('dashboard'), directly call the view
            return dashboard_view(request)

        except RegisteredUser.DoesNotExist:
            return render(request, 'accounts/signin.html', {'error': 'Invalid credentials'})

    return render(request, 'accounts/signin.html')

def dashboard_view(request):
    role = request.session.get('user_role')
    email = request.session.get('user_email')

    if not role:
        return redirect('login')

    users = RegisteredUser.objects.all()

    # If admin, show full dashboard with edit/delete
    if role == 'admin':
        
        return render(request, 'accounts/dashboard.html', {'users': users})

    # If student/faculty, show readonly dashboard
    return render(request, 'accounts/Udashboard.html', {'users': users})

def edit_user(request, id):
    if not request.session.get('user_email'):
        return redirect('login')

    user = get_object_or_404(RegisteredUser, id=id)
    if request.method == 'POST':
        user.name = request.POST['name']
        user.email = request.POST['email']
        user.rollnumber = request.POST['rollnumber']
        user.save()
        return redirect('dashboard')
    return render(request, 'accounts/edit_user.html', {'user': user})

def delete_user(request, id):
    if not request.session.get('user_email'):
        return redirect('login')

    user = get_object_or_404(RegisteredUser, id=id)
    user.delete()
    return redirect('dashboard')

def student_list(request):
    if not request.session.get('user_email'):
        return redirect('login')

    students = RegisteredUser.objects.filter(role='student')
    return render(request, 'accounts/students.html', {'users': students})

def faculty_list(request):
    if not request.session.get('user_email'):
        return redirect('login')

    faculty = RegisteredUser.objects.filter(role='faculty')
    return render(request, 'accounts/faculty.html', {'users': faculty})


def profile_view(request):
    email = request.session.get('user_email')

    if not email:
        messages.error(request, "You must be logged in to view your profile.")
        return redirect('login')

    try:
        user = RegisteredUser.objects.get(email=email)
    except RegisteredUser.DoesNotExist:
        messages.error(request, "User not found.")
        return redirect('login')

    if request.method == 'POST':
        print("POST request received")
        print("FILES:", request.FILES)

        if request.FILES.get('profile_image'):
            print("Profile image uploaded")

            user.profile_image = request.FILES['profile_image']
            user.save()
            messages.success(request, "Profile image updated!")
            return redirect('profile')
        else:
            messages.error(request, "No image selected.")

    return render(request, 'accounts/profile.html', {'user': user})


def logout_view(request):
    request.session.flush()
    return redirect('login')


import logging

logger = logging.getLogger(__name__)

def my_view(request):
    logger.info("This is an info message.")
    logger.warning("This is a warning message.")
    logger.error("This is an error message.")
    