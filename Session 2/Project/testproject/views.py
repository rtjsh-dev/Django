from django.shortcuts import HttpResponse, render

def home(request):
    return render(request, 'home.html')

def profile(request):
    return render(request, 'profile.html')