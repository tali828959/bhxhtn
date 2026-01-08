from django.urls import path
from . import views

app_name = 'thongtinnguoidung'

urlpatterns = [
    path('', views.dang_nhap, name='dangnhap.html'),
    path('base_xangxe.html/', views.trang_chu, name='trangchu.html'),
    path('dangxuat/', views.dang_xuat, name='dangxuat.html'),
]