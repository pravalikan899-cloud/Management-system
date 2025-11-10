from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('employees/', views.employees, name='employees'),
    path('departments/', views.departments, name='departments'),
    path('attendance/', views.attendance, name='attendance'),
    path('contact/', views.contact, name='contact'),
]
