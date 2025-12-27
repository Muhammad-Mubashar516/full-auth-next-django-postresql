from rest_framework import generics, permissions
from django.contrib.auth import get_user_model
from .serializers import UserCreateSerializer

User = get_user_model()

# 👇 SIRF ADMIN KE LIYE VIEW
class AdminUserListView(generics.ListAPIView):
    # Saare users lao
    queryset = User.objects.all().order_by('-date_joined')
    # Wohi serializer use karo jisme 15 fields hain
    serializer_class = UserCreateSerializer
    # 🛡️ Security: Sirf Superuser (Admin) dekh sake
    permission_classes = [permissions.IsAdminUser]