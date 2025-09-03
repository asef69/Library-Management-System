from rest_framework.routers import DefaultRouter
from rest_framework_nested.routers import NestedDefaultRouter

from authors.views import AuthorViewSet
from categories.views import CategoryViewSet
from books.views import BookViewSet
from members.views import MemberViewSet
from borrows.views import BorrowRecordViewSet

router = DefaultRouter()
router.register(r"authors", AuthorViewSet, basename="author")
router.register(r"categories", CategoryViewSet, basename="category")
router.register(r"books", BookViewSet, basename="book")
router.register(r"members", MemberViewSet, basename="member")

author_router = NestedDefaultRouter(router, r"authors", lookup="author")
author_router.register(r"books", BookViewSet, basename="author-books")

member_router = NestedDefaultRouter(router, r"members", lookup="member")
member_router.register(r"borrows", BorrowRecordViewSet, basename="member-borrows")
