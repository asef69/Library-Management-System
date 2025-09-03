from django.db import transaction, connection
from django.utils import timezone
from rest_framework import viewsets, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import BorrowRecord
from .serializers import BorrowRecordSerializer
from books.models import Book
from members.models import Member

class BorrowRecordViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = BorrowRecord.objects.select_related("book","member").all().order_by("-borrow_date")
    serializer_class = BorrowRecordSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        qs = super().get_queryset()
        member_id = self.request.query_params.get("member")
        book_id = self.request.query_params.get("book")
        if member_id: qs = qs.filter(member_id=member_id)
        if book_id: qs = qs.filter(book_id=book_id)
        return qs

class BorrowCreateView(APIView):

    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def post(self, request):
        book_id = request.data.get("book")
        member_id = request.data.get("member")
        due_date = request.data.get("due_date")
        if not (book_id and member_id and due_date):
            return Response({"detail":"book, member, due_date required"}, status=400)

        book = Book.objects.select_for_update().filter(id=book_id).first()
        if not book: return Response({"detail":"Book not found"}, status=404)
        if not book.available:
            return Response({"detail":"Book is not available"}, status=400)

        member = Member.objects.filter(id=member_id, is_active=True).first()
        if not member: return Response({"detail":"Member not found or inactive"}, status=404)

        record = BorrowRecord.objects.create(book=book, member=member, due_date=due_date)
        book.available = False; book.save(update_fields=["available"])
        return Response(BorrowRecordSerializer(record).data, status=status.HTTP_201_CREATED)

class BorrowReturnView(APIView):

    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def post(self, request, pk: int):
        record = BorrowRecord.objects.select_for_update().filter(id=pk, return_date__isnull=True).first()
        if not record:
            return Response({"detail":"Active borrow record not found"}, status=404)

        record.return_date = timezone.now(); record.save(update_fields=["return_date"])
        record.book.available = True; record.book.save(update_fields=["available"])

        return Response({"message":"Book returned successfully.","record_id":record.id, # type: ignore
                         "return_date":record.return_date}, status=200)
