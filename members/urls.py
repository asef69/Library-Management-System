from django.urls import path
from .views import MemberViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r"members", MemberViewSet, basename="member")
urlpatterns = router.urls
