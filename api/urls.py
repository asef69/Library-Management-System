from django.urls import path, include
from .routers import router
from borrows.urls import urlpatterns as borrow_urls
from authors.urls import urlpatterns as author_urls
from dashboard.views import TotalBooksView, TotalMembersView, BorrowedCountView, OverdueCountView

urlpatterns = [
    path("auth/", include("api.auth_urls")),
    path("", include(router.urls)),
    path("", include(author_urls)),
    path("", include(borrow_urls)),
    path("dashboard/total-books/", TotalBooksView.as_view(), name="total_books"),
    path("dashboard/total-members/", TotalMembersView.as_view(), name="total_members"),
    path("dashboard/borrowed-count/", BorrowedCountView.as_view(), name="borrowed_count"),
    path("dashboard/overdue-count/", OverdueCountView.as_view(), name="overdue_count"),
]
