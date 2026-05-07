from django.urls import path
from accounts.views import login, register, me, logout, get_users_with_name


urlpatterns = [
    path('api/accounts/login/', login, name='login'),
    path('api/accounts/register/', register, name='register'),
    path('api/accounts/me/', me, name='me'),
    path('api/accounts/logout/', logout, name='logout'),
    path('api/accounts/get_users_with_name/<str:name>/', get_users_with_name, name='get_users_with_name'),
]