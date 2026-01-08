from django.urls import path
from . import views

app_name = 'quanlyxangxe'

urlpatterns = [
    path('dieuxe/', views.danhsach_dieuxe, name='danhsach_dieuxe'),
    path('dieuxe/themdieuxe', views.them_dieuxe, name='them_dieuxe'),
    path('dieuxe/capnhatdieuxe', views.capnhat_dieuxe, name='capnhat_dieuxe'),
    path('tamung/', views.danhsach_tamung, name='danhsach_tamung'),
    path('tamung/themtamung', views.them_tamung, name='them_tamung'),
    path('tamung/capnhattamung', views.capnhat_tamung, name='capnhat_tamung'),
    path('baocao/', views.baocaothongke, name='baocao_thongke'),
    path('baocao/lenhdieuxe', views.danhsach_in_lenhdieuxe, name='baocao_lenhdieuxe'),
    path('baocao/phieucapxang', views.danhsach_in_phieucapxang, name='baocao_phieucapxang'),
    path('baocao/bangke', views.danhsach_in_nhienlieu, name='baocao_bangke'),

]