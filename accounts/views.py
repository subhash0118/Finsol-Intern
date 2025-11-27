from django.shortcuts import render, redirect, get_object_or_404
from .models import RegisteredUser
from django.contrib import messages
import os
import json
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Avg, Count, F
from django.db import models as djmodels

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

from django.shortcuts import render
def graphs(request):
# Example labels and two datasets (these could come from DB / queries)
 labels = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul"]
 sales = [120, 150, 170, 140, 180, 200, 220]
 revenue = [3000, 4000, 3800, 4200, 4600, 4800, 5200]


 context = {
 'labels': labels,
 'sales': sales,
 'revenue': revenue,
 }
 return render(request, 'charts/graphs.html', context)

import json
from django.shortcuts import render
from accounts.models import Student
from django.db.models import Count, Avg

def chart_dashboard(request):

    qs = Student.objects.all()

    # 1) Department Count
    dept_data = qs.values('Department').annotate(count=Count('StudentID'))
    dept_labels = [d['Department'] for d in dept_data]
    dept_values = [d['count'] for d in dept_data]

    # 2) Year Count
    year_data = qs.values('Year').annotate(count=Count('StudentID'))
    year_labels = [str(y['Year']) for y in year_data]
    year_values = [y['count'] for y in year_data]

    # 3) Average GPA by semester
    avg_sem1 = qs.aggregate(avg=Avg('Sem1_GPA'))['avg']
    avg_sem2 = qs.aggregate(avg=Avg('Sem2_GPA'))['avg']
    avg_sem3 = qs.aggregate(avg=Avg('Sem3_GPA'))['avg']
    avg_sem4 = qs.aggregate(avg=Avg('Sem4_GPA'))['avg']

    # 4) Actual vs Predicted
    actual_gpa = list(qs.values_list('Sem4_GPA', flat=True))
    predicted_gpa = list(qs.values_list('Model_Predicted_Sem4_GPA', flat=True))
    student_indexes = list(range(1, len(actual_gpa) + 1))

    # summary metrics for dashboard cards
    total_students = qs.count()
    num_departments = len(dept_labels)
    # average predicted Sem4 (None safe)
    avg_predicted_sem4 = None
    try:
        avg_predicted_sem4 = qs.aggregate(avg=Avg('Model_Predicted_Sem4_GPA'))['avg']
    except Exception:
        avg_predicted_sem4 = None

    context = {
        "dept_labels": json.dumps(dept_labels),
        "dept_values": json.dumps(dept_values),

        "year_labels": json.dumps(year_labels),
        "year_values": json.dumps(year_values),

        "avg_labels": json.dumps(["Sem1", "Sem2", "Sem3", "Sem4"]),
        "avg_values": json.dumps([avg_sem1, avg_sem2, avg_sem3, avg_sem4]),

        "student_indexes": json.dumps(student_indexes),
        "actual_gpa": json.dumps(actual_gpa),
        "predicted_gpa": json.dumps(predicted_gpa),

        # simple numeric metrics used in header cards (not JSON-encoded)
        "total_students": total_students,
        "num_departments": num_departments,
        "avg_sem4": avg_sem4,
        "avg_predicted_sem4": avg_predicted_sem4,
    }

    return render(request, "accounts/charts/graph.html", context)