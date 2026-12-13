from django.urls import path
from .views import admin_login, admin_logout

urlpatterns = [

    # Admin Login
    path(
        'login/',
        admin_login,
        name='admin-login'
    ),

    # Admin Logout
    path(
        'logout/',
        admin_logout,
        name='admin-logout'
    ),

]