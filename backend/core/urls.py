from django.contrib import admin
from django.urls import path, include
from accounts.views import AdminUserListView  # 👈 Import zaroor karein

urlpatterns = [
    path('admin/', admin.site.urls),
    path('auth/', include('djoser.urls')),
    path('auth/', include('djoser.urls.jwt')),
    
    # 👇 ADMIN API
    path('api/admin/users/', AdminUserListView.as_view()),
]