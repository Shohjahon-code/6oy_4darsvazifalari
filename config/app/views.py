from django.shortcuts import render
from django.http import HttpRequest
from .models import Product, Category


def index(request: HttpRequest):
    products = Product.objects.all()

    context = {
        "title": "ASOSIY SAHIFA",
        "products": products
    }

    return render(request, 'app/index.html', context)


def product(request: HttpRequest):
    categories = Category.objects.all()

    context = {
        "title": "CATEGORIES",
        "categories": categories
    }

    return render(request, 'app/product.html', context)


def home(request: HttpRequest):
    context = {
        "title": "HOME PAGE",
        "text": "Welcome to our website"
    }
    return render(request, 'app/home.html', context)


def about(request: HttpRequest):
    context = {
        "title": "ABOUT US",
        "text": "We are a professional company"
    }
    return render(request, 'app/about.html', context)


def contact(request: HttpRequest):
    context = {
        "title": "CONTACT",
        "phone": "+998 99 999 99 99",
        "email": "info@gmail.com"
    }
    return render(request, 'app/contact.html', context)

