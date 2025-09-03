from django.urls import path
from .views import TotalBooksView, TotalMembersView, BorrowedCountView, OverdueCountView

urlpatterns = [
    path("dashboard/total-books/", TotalBooksView.as_view(), name="total_books"),
    path("dashboard/total-members/", TotalMembersView.as_view(), name="total_members"),
    path("dashboard/borrowed-count/", BorrowedCountView.as_view(), name="borrowed_count"),
    path("dashboard/overdue-count/", OverdueCountView.as_view(), name="overdue_count"),
]
