from django.contrib import admin
from .models import BorrowRecord
@admin.register(BorrowRecord)
class BorrowRecordAdmin(admin.ModelAdmin):
    list_display = ("id","book","member","borrow_date","due_date","return_date","status")
    list_filter = ("due_date","return_date")
    search_fields = ("book__title","member__name","member__email")
