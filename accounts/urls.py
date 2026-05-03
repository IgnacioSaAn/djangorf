from django.urls import path
from accounts.views import login, register, me, logout


urlpatterns = [
    path('api/accounts/login/', login, name='login'),
    path('api/accounts/register/', register, name='register'),
    path('api/accounts/me/', me, name='me'),
    path('api/accounts/logout/', logout, name='logout'),
]