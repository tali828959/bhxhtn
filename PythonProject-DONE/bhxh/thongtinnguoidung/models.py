from django.db import models

import quanlyxangxe.models


# Create your models here.

class PHONGBAN(models.Model):
    ID = models.AutoField(primary_key=True)
    MADV = models.CharField(max_length=10)
    TENDV = models.CharField(max_length=100)

    class Meta:
        managed = False  # Không tạo migrate bảng này
        db_table = 'PHONG'

class NguoiDung(models.Model):
    id = models.AutoField(primary_key=True)
    MAND = models.CharField(max_length=255)
    MATKHAU = models.CharField(max_length=255)
    TENND = models.CharField(max_length=255)
    PHANQUYEN = models.CharField(max_length=50, null=True, blank=True)

    class Meta:
        managed = False  # Không tạo migrate bảng này
        db_table = 'NguoiDung'

class NhanVien(models.Model):
    ID = models.AutoField(primary_key=True)
    SOBHXH = models.CharField(max_length=10)
    HOTEN = models.CharField(max_length=100)
    SOCMND = models.CharField(max_length=12)
    CONGVIEC = models.CharField(max_length=100)
    ID_PHONG = models.ForeignKey(PHONGBAN, on_delete=models.CASCADE, db_column='ID_PHONG')
    GIOITINH = models.CharField(max_length=10)
    ISVP = models.CharField(max_length=10)

    class Meta:
        managed = False  # Không tạo migrate bảng này
        db_table = 'NV_VP'