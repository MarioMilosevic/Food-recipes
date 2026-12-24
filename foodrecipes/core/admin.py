from django.contrib import admin
from django.utils.html import format_html

from .models import Category, Recipe, Ingredient, RecipeImage


class RecipeImageInline(admin.TabularInline):
    model = RecipeImage
    extra = 3

class IngredientInline(admin.TabularInline):
    model = Ingredient
    extra = 3

class RecipesAdmin(admin.ModelAdmin):
    list_display = ['id', "title", "category", "time_to_prepare", "image_preview"]
    prepopulated_fields = {"slug": ("title",)}
    inlines = [IngredientInline,RecipeImageInline]

    def image_preview(self, obj):
        if obj.thumbnail:
            return format_html('<img src="{}" width="50" />', obj.thumbnail.url)
        else:
            return 'No image available'


admin.site.register(Category)
admin.site.register(Recipe, RecipesAdmin)
