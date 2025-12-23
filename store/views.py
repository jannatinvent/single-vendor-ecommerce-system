# store/views.py
from django.shortcuts import render
from products.models import Product

def home(request):
    products = Product.objects.all()
    return render(request, 'store/home.html', {'products': products})
