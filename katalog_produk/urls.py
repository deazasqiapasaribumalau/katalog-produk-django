from django.contrib import admin
from django.urls import path, include
from produk import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.homepage, name='homepage'),
    path('produk/', include('produk.urls')),
    path('kontak/', views.kontak, name='kontak'),
]
