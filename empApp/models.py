from django.db import models


# Create your models here.
class Position(models.Model):
    position_name = models.CharField(max_length=50)
    position_desc = models.TextField(max_length=300, blank=True)

    def __str__(self):
        return self.position_name


class Location(models.Model):
    location_name = models.CharField(max_length=100)
    location_desc = models.TextField(max_length=300, blank=True)

    def __str__(self):
        return self.location_name


class Department(models.Model):
    dept_name = models.CharField(max_length=25)
    date_created = models.DateTimeField(auto_now_add= True)
    dept_desc = models.TextField(max_length=300)

    def __str__(self,):
        return self.dept_name
    class Meta:
        db_table = 'dept_tb1'
        ordering = ('-dept_name',)


class Employee(models.Model):
    EMP_GENDER = (
        ('Male', 'Male'),
        ('Female', 'Female'),
    )
    EMP_TITLE = (
        ('mr', 'Mr'),
        ('miss', 'Miss'),
        ('mrs', 'Mrs'),
    )

 

    emp_title = models.CharField(max_length=10, choices=EMP_TITLE)
    emp_name = models.CharField(max_length=35 , null=False)
    emp_age = models.IntegerField()
    emp_date_joined = models.DateTimeField(auto_now_add=True)
    emp_phone = models.CharField(max_length=15 , unique=True)
    emp_dob = models.DateField(blank=False , null=False)
    emp_salary = models.DecimalField(max_digits=10 ,decimal_places= 2)
    emp_email= models.EmailField(max_length=35 , unique=True, null= False)
    emp_gender = models.CharField(max_length=10 , choices = EMP_GENDER)
    emp_department = models.ForeignKey(Department , on_delete= models.CASCADE , null=True , blank= True)
    emp_address = models.TextField(max_length= 300 , null=True , blank=True)
    emp_image = models.ImageField(upload_to='images/', null=True, blank=True)
    emp_position = models.ForeignKey(Position, on_delete=models.SET_NULL, null=True, blank=True)
    emp_location = models.TextField(max_length=300, null=True, blank=True)


    def __str__(self):
        return self .emp_name
    
    class Meta:
        db_table = 'emp_tbl'
        ordering =('-emp_title',) #hyphen will make the last on the tuple or list to become first

        
        

        #hrapp_db
        # python manage.py migrate

        #python manage.py createsuperuser  
