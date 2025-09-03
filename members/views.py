from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from rest_framework.permissions import IsAdminUser, IsAuthenticated

from borrows.models import BorrowRecord
from borrows.serializers import BorrowRecordSerializer
from common.permissions import IsAdminOrReadOnly
from .models import Member
from .serializers import MemberSerializer

class MemberViewSet(viewsets.ModelViewSet):
    queryset = Member.objects.all().order_by("-membership_date")
    serializer_class = MemberSerializer
    def get_permissions(self):
        return [IsAdminUser()] if self.action in ["list","create","destroy"] else [IsAuthenticated()]
    

class BorrowRecordViewSet(viewsets.ModelViewSet):
    queryset = BorrowRecord.objects.select_related("book", "member").all().order_by("-borrow_date")
    serializer_class = BorrowRecordSerializer
    permission_classes = [IsAdminOrReadOnly]

    def get_queryset(self):
        queryset = super().get_queryset()
        member_id = self.kwargs.get("member")  # Retrieves `member` from URL
        if member_id:
            queryset = queryset.filter(member__id=member_id)
        return queryset    
