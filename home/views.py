from django.shortcuts import render
from empApp.models import Employee


def home(request):
    employees = Employee.objects.all()
    return render(request, 'empApp/home.html', {
        'employees': employees
    })

