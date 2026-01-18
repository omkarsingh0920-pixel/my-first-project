from django.contrib import admin

from .models import Employee

@admin.register(Employee)
class employeeadmin(admin.ModelAdmin) :
 list_display = ('name', 'email', 'department', 'salary', 'joining_date')