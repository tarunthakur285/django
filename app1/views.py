from django.shortcuts import render
from django.http import HttpResponse

def product_list(request):
    products = [
        {"name": "Laptop", "price": 75000, "picture": "laptop.png"},
        {"name": "Smartphone", "price": 30000, "picture": "phone.png"},
        {"name": "Tablet", "price": 20000, "picture": "tablet.png"},
         {"name": "Headphones", "price": 2500, "picture": "headphones.png"},
    ]
    return render(request, 'first.html', {'products': products})

def user_profile(request,username):
    return HttpResponse(f"User profile for {username}")
def home(request):
    return render(request, 'base.html')
def about(request):
    return render(request, 'child.html')