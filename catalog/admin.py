from django.contrib import admin
from .models import Category, Yarn

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Yarn)
class YarnAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'composition', 'price', 'in_stock']
    list_filter = ['category', 'composition', 'in_stock']
    search_fields = ['name', 'color']
    list_editable = ['price', 'in_stock']
