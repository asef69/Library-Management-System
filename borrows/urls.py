from django.urls import path
from .views import BorrowRecordViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r"borrows", BorrowRecordViewSet, basename="borrow")

urlpatterns = router.urls
