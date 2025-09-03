from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser
from django.utils import timezone

from books.models import Book
from members.models import Member
from borrows.models import BorrowRecord

class TotalBooksView(APIView):
    permission_classes = [IsAdminUser]
    def get(self, request): return Response({"total_books": Book.objects.count()})

class TotalMembersView(APIView):
    permission_classes = [IsAdminUser]
    def get(self, request): return Response({"total_members": Member.objects.count()})

class BorrowedCountView(APIView):
    permission_classes = [IsAdminUser]
    def get(self, request):
        return Response({"borrowed_count": BorrowRecord.objects.filter(return_date__isnull=True).count()})

class OverdueCountView(APIView):
    permission_classes = [IsAdminUser]
    def get(self, request):
        today = timezone.now().date()
        return Response({"overdue_count": BorrowRecord.objects.filter(return_date__isnull=True, due_date__lt=today).count()})
