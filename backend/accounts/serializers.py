from djoser.serializers import UserCreateSerializer
from django.contrib.auth import get_user_model
User = get_user_model()

class UserCreateSerializer(UserCreateSerializer):
    class Meta(UserCreateSerializer.Meta):
        model = User
        # 👇 SIRF YEHI FIELDS AAPKE FORM MEIN HAIN
        fields = ('id', 'email', 'username', 'password', 'full_name', 'age', 'gender', 'is_superuser')