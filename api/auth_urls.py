from django.contrib.auth.models import User
from django.urls import path
from rest_framework import generics, permissions
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework.serializers import ModelSerializer

class RegisterSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = ["username","password","email"]
        extra_kwargs = {"password": {"write_only": True}}
    def create(self, validated_data):
        user = User(username=validated_data["username"], email=validated_data.get("email",""))
        user.set_password(validated_data["password"]); user.save(); return user

class RegisterView(generics.CreateAPIView):
    permission_classes = [permissions.AllowAny]
    serializer_class = RegisterSerializer

class LogoutView(generics.GenericAPIView):
    permission_classes = [permissions.IsAuthenticated]
    def post(self, request):  
        return __import__("rest_framework").response.Response({"message":"Logged out"})

urlpatterns = [
    path("register/", RegisterView.as_view(), name="auth_register"),
    path("login/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("logout/", LogoutView.as_view(), name="auth_logout"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]
