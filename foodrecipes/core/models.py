from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models


class DifficultyOptions(models.TextChoices):
    EASY = "easy", "Easy"
    MEDIUM = "medium", "Medium"
    HARD = "hard", "Hard"


class Category(models.Model):
    name = models.CharField(max_length=64, unique=True)

    class Meta:
        db_table = 'category'

    def __str__(self) -> str:
        return self.name


class Ingredient(models.Model):
    name = models.CharField(max_length=200)


class Recipe(models.Model):
    title = models.CharField(max_length=200)
    description = models.CharField(max_length=300)
    slug = models.SlugField(max_length=64, null=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    time_to_prepare = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(600)])
    number_of_portions = models.IntegerField()
    difficulty = models.CharField(max_length=7, choices=DifficultyOptions.choices, default=DifficultyOptions.MEDIUM)
    ingredients = models.ForeignKey(Ingredient, on_delete=models.CASCADE, null=True)

    # thumbnail = models.ImageField()

    # TODO: Metoda clean() ne dozvoljava recept sa težinom 'laka' kome priprema traje duže od 120 minuta

    def clean(self):
        if self.difficulty == DifficultyOptions.EASY and self.time_to_prepare > 120:
            raise ValidationError({
                "difficulty": "Recipe cannot be easy if it takes over 120 minutes to prepare"
            })

    def __str__(self) -> str:
        return self.title

# class RecipeImage(models.Model):
#     recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE)
#     image
