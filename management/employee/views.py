from django.shortcuts import render,redirect,get_object_or_404
from .models import Employee

def employee_list(request):
 employees = Employee.objects.all()
 return render(request,'employee/index.html',{'employees': employees})

def add_employee(request):
 if request.method == 'POST':
  Employee.objects.create(name=request.POST['name'],email=request.POST['email'],department=request.POST['department'],salary=request.POST['salary'],joining_date=request.POST['joining_date'])
  return redirect('employee_list')
 return render(request,'employee/add_employee.html')


