from django.urls import path
from . import views

urlpatterns = [
    path('', views.daftar_produk, name='daftar_produk'),
    path('<int:id>/', views.detail_produk, name='detail_produk'),
]
