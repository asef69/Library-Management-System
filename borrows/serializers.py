from rest_framework import serializers
from .models import BorrowRecord

class BorrowRecordSerializer(serializers.ModelSerializer):
    book_title = serializers.ReadOnlyField(source="book.title")
    member_name = serializers.ReadOnlyField(source="member.name")
    status = serializers.ReadOnlyField()
    class Meta:
        model = BorrowRecord
        fields = ["id","book","book_title","member","member_name",
                  "borrow_date","due_date","return_date","status"]
