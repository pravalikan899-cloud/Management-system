from django.shortcuts import render, redirect
from .models import Employee, Department, Attendance, Contact

def home(request):
    total_employees = Employee.objects.count()
    total_departments = Department.objects.count()
    total_present = Attendance.objects.filter(status='Present').count()
    return render(request, 'home.html', {
        'total_employees': total_employees,
        'total_departments': total_departments,
        'total_present': total_present,
    })


def employees(request):
    data = Employee.objects.all()
    return render(request, 'employees.html', {'employees': data})


def departments(request):
    data = Department.objects.all()
    return render(request, 'departments.html', {'departments': data})


def attendance(request):
    data = Attendance.objects.all()
    return render(request, 'attendance.html', {'attendance': data})


def contact(request):
    if request.method == "POST":
        Contact.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            message=request.POST['message']
        )
        return redirect('contact')
    return render(request, 'contact.html')


# Create your views here.
