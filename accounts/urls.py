from django.urls import path

from .views import api_login, api_register, login_view, register_view

urlpatterns = [
    path('', login_view, name='login'),
    path('register/', register_view, name='register'),
    path('api/token/', api_login, name='api_token'),
    path('api/register/', api_register, name='api_register'),
]
