from django.contrib import admin
from django.urls import path
from jwt_demo import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/register/', views.register_view),
    path('api/login/', views.login_view),
    path('api/refresh/', views.refresh_view),
    path('api/decode/', views.decode_view),
]
