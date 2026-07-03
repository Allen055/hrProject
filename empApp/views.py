from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Employee, Department, Position, Location
from .forms import EmployeeForm, DepartmentForm, PositionForm, LocationForm


# Create your views here.
def list_emp(request):
   employees = Employee.objects.all()
   context = {'employees': employees}
   return render (request, "empApp/home.html", context) 



def create_emp(request):
    if request.method == 'GET':
      context = {'form' : EmployeeForm()}
      return render(request, 'empApp/create_emp_form.html', context)
    elif request.method == 'POST':
         form = EmployeeForm(request.POST, request.FILES)
         if form.is_valid():
            form.save()
            return redirect('home')
         else:
            print('form errors:', form.errors)
            return render(request, 'empApp/create_emp_form.html', {'form' : form})
         

         
def get_emp(request,id):
   emp = get_object_or_404(Employee,pk=id)
   print(emp)
   context ={'emp' : emp}
   if request.method == 'GET':
      return render(request, 'empApp/show_emp.html',context)
    

def emp_edit(request,id):
    emp = get_object_or_404(Employee, id=id)

    if request.method == 'GET':
          context = {'form': EmployeeForm(instance=emp), 'id':id}
          return render(request, 'empApp/emp_edit.html', context)
       
    elif request.method == 'POST':
          form = EmployeeForm(request.POST, request.FILES, instance=emp)
          if form.is_valid():
             form.save()
          return redirect('home')
          
          
def delete_emp(request, id):
   emp = get_object_or_404(Employee, pk=id)
   context = {'emp': emp}

   if request.method == 'GET':
      return render(request, 'empApp/confirm_delete.html',context)
   elif request.method == 'POST':
      emp.delete()
      return redirect('home')
   

   
def create_dept(request):
       if request.method == 'GET':
           context = {'form': DepartmentForm()}
           return render(request, 'empApp/create_dept_form.html',context)
       elif request.method == 'POST':
           form = DepartmentForm(request.POST)
           if form.is_valid():
               form.save()
               return redirect('list_dept')
           else:
                return render(request, 'empApp/create_dept_form.html',
                            {'form': form})
                
def get_dept(request,id):
   dept = get_object_or_404(Department, pk=id)
   print(dept)
   context = {'dept':dept}
   if request.method == 'GET':
       return render(request,'empApp/show_dept.html',context)
   
def dept_edit(request,id):
       dept = get_object_or_404(Department, id=id)

       if request.method == 'GET':
           context = {'form': DepartmentForm(instance=dept), 'id':id}
           return render(request, 'empApp/dept_edit.html',context)
       
       elif request.method =='POST':
           form= DepartmentForm(request.POST, instance=dept)
           if form.is_valid():
               form.save()
               return redirect('list_dept')
           else:
                return render(request, 'empApp/dept_edit.html', context)
           
def delete_dept(request, id):
    dept = get_object_or_404(Department, pk=id)
    context = {'dept':dept}

    if request.method =='GET':
        return render(request, 'empApp/dept_delete.html',context)
    elif request.method == 'POST':
        dept.delete()
        return redirect('list_dept')


def list_dept(request):
    departments = Department.objects.all()
    context = {'departments': departments}
    return render(request, 'empApp/list_dept.html', context)


def upload_image(request):
    submitted = False
    if request.method == 'POST':
        form = EmployeeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = EmployeeForm()
        if 'submitted' in request.GET:
            submitted = True

    return render(request, 'empApp/image_form.html', {'form': form, 'submitted': submitted})




def dropdownsearch(request):
    positions = Position.objects.all()
    locations = Location.objects.all()
    employees = Employee.objects.all()

    position_val = request.GET.get('position')
    location_val = request.GET.get('location')

    if position_val:
        employees = employees.filter(position_id=position_val)

    if location_val:
        employees = employees.filter(location_id=location_val)

    context = {
        'employees': employees,
        'positions': positions,
        'locations': locations,
        'position_val': position_val,
        'location_val': location_val,
    }

    return render(request, 'empApp/home.html', context)



# def list_position(request):
#     query = request.GET.get('q')
#     positions = Position.objects.all()

#     if query:
#         positions = positions.filter(title__icontains=query)  # FIX FIELD

#     return render(request, 'empApp/list_position.html', {
#         'positions': positions
#     })


def create_position(request):
    if request.method == 'GET':
        form = PositionForm()
        return render(request, 'empApp/create_position_form.html', {'form': form})

    elif request.method == 'POST':
        form = PositionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list_position')

        return render(request, 'empApp/create_position_form.html', {'form': form})
    

def get_position(request, id):
    position = get_object_or_404(Position, pk=id)
    return render(request, 'empApp/show_position.html', {
        'position': position
    })



def edit_position(request, id):
    position = get_object_or_404(Position, id=id)

    if request.method == 'GET':
        form = PositionForm(instance=position)
        return render(request, 'empApp/create_position_form.html', {
            'form': form,
            'position': position,
        })

    elif request.method == 'POST':
        form = PositionForm(request.POST, instance=position)
        if form.is_valid():
            form.save()
            return redirect('list_position')

        return render(request, 'empApp/create_position_form.html', {
            'form': form,
            'position': position,
        })


def delete_position(request, id):
    position = get_object_or_404(Position, id=id)
    position.delete()
    return redirect('list_position')


def position_page(request):
    query = request.GET.get('q')

    positions = Position.objects.all()

    if query:
        positions = positions.filter(position_name__icontains=query)

    return render(request, 'empApp/position.html', {
        'positions': positions
    })







def create_location(request):
    if request.method == 'GET':
        form = LocationForm()
        return render(request, 'empApp/create_location_form.html', {'form': form})

    elif request.method == 'POST':
        form = LocationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list_location')

        return render(request, 'empApp/create_location_form.html', {'form': form})
    
    
def get_location(request, id):
    location = get_object_or_404(Location, pk=id)

    context = {
        'location': location
    }

    return render(request, 'empApp/show_location.html', context)



def location_page(request):
    query = request.GET.get('q')

    locations = Location.objects.all()

    if query:
        locations = locations.filter(location_name__icontains=query)

    return render(request, 'empApp/location.html', {
        'locations': locations
    })



def edit_location(request, id):
    location = get_object_or_404(Location, id=id)

    if request.method == 'GET':
        form = LocationForm(instance=location)
        return render(request, 'empApp/create_location_form.html', {
            'form': form,
            'location': location,
        })

    elif request.method == 'POST':
        form = LocationForm(request.POST, instance=location)
        if form.is_valid():
            form.save()
            return redirect('list_location')

        return render(request, 'empApp/create_location_form.html', {
            'form': form,
            'location': location,
        })


def delete_location(request, id):
    location = get_object_or_404(Location, id=id)
    location.delete()
    return redirect('list_location')


def home(request):
    employees = Employee.objects.all()
    context = {'employees': employees}
    return render(request, "empApp/home.html", context)

