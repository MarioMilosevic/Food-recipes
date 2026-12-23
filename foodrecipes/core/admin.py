from django.contrib import admin

from .models import Category, Recipe, Ingredient


class RecipesAdmin(admin.ModelAdmin):
    list_display = ['id', "name"]


admin.site.register(Category)
admin.site.register(Recipe)
admin.site.register(Ingredient)
