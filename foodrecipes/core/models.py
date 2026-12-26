from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models

from core.helpers.image_compressor import ImageCompressor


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


class Recipe(models.Model):
    title = models.CharField(max_length=200)
    description = models.CharField(max_length=300)
    slug = models.SlugField(max_length=64, unique=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    time_to_prepare = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(600)])
    number_of_portions = models.IntegerField(validators=[MinValueValidator(1)])
    difficulty = models.CharField(max_length=7, choices=DifficultyOptions.choices, default=DifficultyOptions.MEDIUM)
    thumbnail = models.ImageField(upload_to="recipes/", blank=True)

    def clean(self):
        if self.difficulty is None:
            raise ValidationError({
                "difficulty": "Difficulty cannot be empty value"
            })
        if self.difficulty == DifficultyOptions.EASY and self.time_to_prepare > 120:
            raise ValidationError({
                "difficulty": "Recipe cannot be easy if it takes over 120 minutes to prepare"
            })

    def save(self, *args, **kwargs):
        ImageCompressor().compress_field(self.thumbnail)
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return self.title


class Ingredient(models.Model):
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name='ingredients')
    name = models.CharField(max_length=200)
    amount = models.DecimalField(max_digits=7, decimal_places=2, null=True)
    unit = models.CharField(max_length=20, blank=True)

    def __str__(self) -> str:
        return self.name

class RecipeImage(models.Model):
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="recipes/gallery")

    def __str__(self) -> str:
        return f"Slika za {self.recipe.title}"

    def save(self, *args, **kwargs):
        ImageCompressor().compress_field(self.image)
        super().save(*args, **kwargs)
