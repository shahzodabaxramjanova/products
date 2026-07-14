from django.contrib import admin
from .models import Company, Category, Product
# Register your models here.



@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    search_fields = ["name", "country"]


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    search_fields = ["title"]


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    search_fields = ["title"]
    list_filter = ["company", "category"]