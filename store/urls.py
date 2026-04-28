from django.urls import path
from . import views
from .views_db import db_dashboard

urlpatterns = [
    path('', views.gender_select, name='gender_select'),
    path('set-gender/<str:gender>/', views.set_gender, name='set_gender'),
    path('home/', views.home, name='home'),
    path('shop/', views.shop, name='shop'),
    path('quiz/', views.quiz, name='quiz'),
    path('cart/', views.cart_view, name='cart'),
    path('cart/add/<str:pid>/', views.cart_add, name='cart_add'),
    path('cart/remove/<str:pid>/', views.cart_remove, name='cart_remove'),
    path('cart/update/', views.cart_update, name='cart_update'),
    path('checkout/', views.checkout, name='checkout'),
    path('checkout/success/', views.checkout_success, name='checkout_success'),
    # Database Dashboard (staff only)
    path('db-dashboard/', db_dashboard, name='db_dashboard'),
]
