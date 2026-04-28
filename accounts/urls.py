from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),
    path('profile/upload/', views.upload_picture, name='upload_picture'),
    path('profile/delete/', views.delete_picture, name='delete_picture'),
    path('users/', views.admin_users_view, name='admin_users'),
]
