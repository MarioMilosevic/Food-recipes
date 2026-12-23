from django.http.response import HttpResponseNotFound
from django.shortcuts import render

from ..models import Recipe


def get_all_recipes(request):
    recipes = Recipe.objects.order_by('-id')[:6]
    return render(request, 'home.html', {"recipes": recipes})


def get_single_recipe(request, slug):
    try:
        recipe = Recipe.objects.get(slug=slug)
        return render(request, "recipe.html", {"recipe": recipe})
    except Recipe.DoesNotExist:
        return HttpResponseNotFound("This recipe doesn't exist")


def get_recipes_per_category_id(request, id):
    try:
        recipes = Recipe.objects.get(category_id=id)
        print("ovo me ovdjena zanima",recipes)
        return render(request, 'category.html', {"recipes": recipes})
    except Recipe.DoesNotExist:
        return HttpResponseNotFound("These recipes don't exist")
