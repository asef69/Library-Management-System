from rest_framework import serializers
from .models import Book


class BookSerializer(serializers.ModelSerializer):
    author_name = serializers.ReadOnlyField(source="author.name")
    category_name = serializers.ReadOnlyField(source="category.name")
    class Meta:
        model = Book
        fields = ["id","title","isbn","author","author_name","category","category_name",
                  "available","created_at","updated_at"]