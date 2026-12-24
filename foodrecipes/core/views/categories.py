from django.shortcuts import render
from ..models import Category



def get_categories(request):
    categories = Category.objects.all()
    return render(request, 'categories.html', {"categories":categories})

