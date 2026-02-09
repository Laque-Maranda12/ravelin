from django.contrib import admin
from .models import Category, Product, Request

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "price", "category", "created_at")
    list_filter = ("category",)
    search_fields = ("name",)

@admin.register(Request)
class RequestAdmin(admin.ModelAdmin):
    list_display = ("id", "created_at", "name", "phone", "product", "status")
    list_filter = ("status", "created_at")
    search_fields = ("name", "phone", "email")
