from rest_framework import viewsets
from common.permissions import IsAdminOrReadOnly
from books.models import Book
from books.serializers import BookSerializer
from authors.models import Author
from rest_framework.response import Response

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.select_related("author", "category").all().order_by("-created_at")
    serializer_class = BookSerializer
    permission_classes = [IsAdminOrReadOnly]

    def get_queryset(self):
        queryset = super().get_queryset()
        author_id = self.kwargs.get("author")  # Retrieves `author` from URL
        if author_id:
            queryset = queryset.filter(author__id=author_id)
        return queryset
