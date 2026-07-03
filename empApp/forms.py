from django.forms import ModelForm
from django import forms
from .models import Employee, Department, Position, Location 


class EmployeeForm(ModelForm):
    class Meta:
        model = Employee
        fields = [
            'emp_title', 'emp_name',
            'emp_age',
            'emp_phone',
            'emp_dob', 'emp_salary','emp_email',
            'emp_gender', 'emp_address', 'emp_position', 'emp_location',
            'emp_image', 
            'emp_department',
        ]



class DepartmentForm(ModelForm):
    class Meta:
        model = Department
        fields = [
            'dept_name', 'dept_desc',
        ]


class PositionForm(ModelForm):
    class Meta:
        model= Position
        fields = ['position_name', 'position_desc',] 


class LocationForm(ModelForm):
    class Meta:
        model= Location
        fields = ['location_name', 'location_desc',] 



