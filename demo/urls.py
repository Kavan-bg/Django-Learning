from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('home/', views.home, name='home'),
    path('users/', views.users, name='users'),  # Registration page
    path('login/', views.user_login, name='login'),  # Login page
    path('logout/', views.user_logout, name='logout'),  # Logout page
    path('student_register/', views.student_register, name='add_student'),   # for forms.Form
    path('success/', views.success, name='success'),  # success page

]
