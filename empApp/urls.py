from django.urls import path
from .import views

urlpatterns = [
    path('create/', views.create_emp, name='emp_create'),
    path('edit/<int:id>', views.emp_edit, name='emp_edit'),
    path('delete/<int:id>', views.delete_emp, name='emp_delete'),
    path('show_emp/<int:id>', views.get_emp, name='emp_show'),
    path('show_dept/<int:id>', views.get_dept, name='dept_show'),
    path('dept_create/', views.create_dept, name='dept_create'),
    path('dept_edit/<int:id>', views.dept_edit, name='dept_edit'),
    path('dept_delete/<int:id>', views.delete_dept, name='dept_delete'),
    path('list_dept/', views.list_dept, name='list_dept'),

    # POSITION
    path('positions/', views.position_page, name='list_position'),
    path('positions/create/', views.create_position, name='create_position'),
    path('positions/edit/<int:id>/', views.edit_position, name='edit_position'),
    path('positions/delete/<int:id>/', views.delete_position, name='delete_position'),

    # LOCATION
    path('locations/', views.location_page, name='list_location'),
    path('locations/create/', views.create_location, name='create_location'),
    path('locations/edit/<int:id>/', views.edit_location, name='edit_location'),
    path('locations/delete/<int:id>/', views.delete_location, name='delete_location'),
    path('', views.home, name='home'),

    # POSITION
    path('positions/show/<int:id>/', views.get_position, name='position_show'),

    # LOCATION
    path('locations/show/<int:id>/', views.get_location, name='location_show'),
]


    



        #/positions/create/
        #/positions/edit/1/
        #/positions/delete/1/
        #/locations/create/
        #/locations/edit/1/
        #/locations/delete/1/

