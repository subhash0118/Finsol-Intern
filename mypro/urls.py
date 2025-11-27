from django.contrib import admin
from django.urls import path
from accounts import views  
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home_view,name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path("charts/", views.chart_dashboard, name="graph"),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('Udashboard/', views.dashboard_view, name='Udashboard'),
    path('students/', views.student_list, name='students'),
    path('faculty/', views.faculty_list, name='faculty'),
    path('profile/', views.profile_view, name='profile'),
    path('logout/', views.logout_view, name='logout'),



    path('edit/<int:id>/', views.edit_user, name='edit_user'),
    path('delete/<int:id>/', views.delete_user, name='delete_user'),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

