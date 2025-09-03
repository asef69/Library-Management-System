from django.contrib import admin
from .models import Book





@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("id","title","isbn","author","category","available")
    list_filter = ("available","category")
    search_fields = ("title","isbn")
