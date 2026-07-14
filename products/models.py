from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.

class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Company(models.Model):
    name = models.CharField(max_length=120)
    country = models.CharField(max_length=120)

    def __str__(self):
        return self.name


class Category(BaseModel):
    title = models.CharField(max_length=120)

    def __str__(self):
        return self.title


class Product(BaseModel):
    title = models.CharField(max_length=120)
    description = models.TextField(null=True, blank=True)
    price = models.PositiveIntegerField(validators=[MinValueValidator(1000), MaxValueValidator(10000000)])
    quantity = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(1000)])
    image = models.ImageField(upload_to="products/", default="default.jpg")
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    company = models.ForeignKey(Company, on_delete=models.CASCADE)

    def __str__(self):
        return f"Category: {self.category.title} | Product: {self.title}"