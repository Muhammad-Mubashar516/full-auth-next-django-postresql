from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    # Standard Fields
    email = models.EmailField(unique=True)
    
    # 👇 Custom Fields (Aapki Requirement)
    full_name = models.CharField(max_length=100)
    age = models.IntegerField(null=True, blank=True)
    gender = models.CharField(max_length=10, choices=[('Male', 'Male'), ('Female', 'Female')], default='Male')
    
    # System Fields
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'full_name']

    def __str__(self):
        return self.email