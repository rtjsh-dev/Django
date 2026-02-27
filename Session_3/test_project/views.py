from django.shortcuts import render, HttpResponse
from .models import Employee

# Create your views here.
def home(request):
    return render(request, "home.html")

def profile(request):
    employees = Employee.objects.all()  # fetch all employees
    context = {
        'employees': employees  # pass to template
    }
    print(context)
    return render(request, "profile.html", context)

def contacts(request):
    return render(request, "contacts.html")