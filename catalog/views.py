from django.shortcuts import render
from.models import Category , Product
# Create your views here.



def home(request):
    category = Category.objects.all()
    products = Product.objects.all()
    context = {
        'category':category,
        'products': products
    }
    return render(request , "catalog/home.html" , context)

def categorypage(request):
    return render(request , "catalog/categoryPage.html")