from django.db import models
from thongtinnguoidung.models import NhanVien,PHONGBAN

# Create your models here.

class Xe(models.Model):
    ID = models.AutoField(primary_key=True)
    SODK = models.CharField(max_length=20)
    TENXE = models.CharField(max_length=100)
    DINHMUC = models.CharField(max_length=10)
    ID_NV = models.ForeignKey(NhanVien, on_delete=models.CASCADE, db_column='ID_NV')
    SOCHO = models.CharField(max_length=10)

    class Meta:
        managed = False  # Không tạo migrate bảng này
        db_table = 'Xe'




class DieuXe(models.Model):
    ID = models.AutoField(primary_key=True)
    NGAY = models.DateField()
    SO = models.CharField(max_length=10)
    ID_XE = models.ForeignKey(Xe, on_delete=models.CASCADE, db_column='ID_XE')
    ID_PHONG = models.ForeignKey(PHONGBAN, on_delete=models.CASCADE, db_column='ID_PHONG')
    ID_NV = models.ForeignKey(NhanVien, on_delete=models.CASCADE, db_column='ID_NV')
    NOIDEN = models.CharField(max_length=100)
    CONGVIEC = models.CharField(max_length=100)
    NGAYDI = models.DateField()
    NGAYDEN = models.DateField()
    SOKM = models.CharField(max_length=10)
    NHIENLIEU = models.CharField(max_length=10)
    TAMUNG = models.CharField(max_length=10)
    BANGCHU = models.CharField(max_length=100)
    DAU = models.CharField(max_length=10)
    DUOI = models.CharField(max_length=10)

    class Meta:
        managed = False  # Không tạo migrate bảng này
        db_table = 'DieuXe'