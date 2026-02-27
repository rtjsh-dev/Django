from django.contrib import admin
from .models import Employee, Category
# Register your models here.
class EmployeeAdmin(admin.ModelAdmin):
    list_display= ['id', 'first_name', 'last_name', 'designation', 'age', 'photo', 'category__id', 'category']
    ordering = ['id']

class CategoryAdmin(admin.ModelAdmin):
    list_display= ['id', 'category', 'created_At', 'updated_At']
    ordering = ['id']

admin.site.register(Employee, EmployeeAdmin)
admin.site.register(Category, CategoryAdmin)