from django.db import models
from books.models import Book
from members.models import Member
from datetime import date
# Create your models here.

class BorrowRecord(models.Model):
    book = models.ForeignKey(Book, on_delete=models.PROTECT, related_name="borrows")
    member = models.ForeignKey(Member, on_delete=models.CASCADE, related_name="borrows")
    borrow_date = models.DateTimeField(auto_now_add=True)
    due_date = models.DateField()
    return_date = models.DateTimeField(null=True, blank=True)

    @property
    def status(self) -> str:
        if self.return_date: return "returned"
        return "overdue" if date.today() > self.due_date else "borrowed"

    def __str__(self): return f"{self.book} -> {self.member} ({self.status})"
