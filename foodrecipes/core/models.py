from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=64, unique=True)

    class Meta:
        db_table = 'category'
    def __str__(self) -> str:
        return self.name


class Recipe(models.Model):
    title = models.CharField(max_length=200)
    description = models.CharField(max_length=300)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    time_to_prepare = models.IntegerField()
    number_of_portions = models.IntegerField()
    # difficulty = (easy, medium, hard)
    # thumbnail = models.ImageField()
    # ingredients

    def __str__(self) -> str:
        return self.title


# class RecipeImage(models.Model):
#     recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE)
#     image
class Ingredient(models.Model):
    name = models.CharField(max_length=200)
