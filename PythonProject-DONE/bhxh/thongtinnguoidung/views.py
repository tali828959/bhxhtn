from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .models import NguoiDung
from pyexpat.errors import messages
from .decorators import nocache  # import hàm decorator vừa tạo

@nocache
def some_view(request):
    if not request.session.get('id'):
        return redirect('dangnhap')
    # logic khác
    return render(request, "some_template.html")

# Create your views here.

# def dang_nhap(request):
#     if request.method == "POST":
#         username = request.POST.get("username")
#         password = request.POST.get("password")
#         try:
#             user = NguoiDung.objects.get(MAND=username)
#
#             if password == user.MATKHAU:
#                 request.session['id'] = user.id
#                 request.session['username'] = user.MAND
#                 request.session['ten'] = user.TENND
#                 request.session['phanquyen'] = user.PHANQUYEN
#                 return redirect('base_xangxe.html')
#             else:
#                 return render(request, 'dangnhap.html', {'login_result': "Sai mật khẩu"})
#         except NguoiDung.DoesNotExist:
#             return render(request, 'dangnhap.html', {'login_result': "Không tồn tại người dùng"})
#     return render(request, 'thongtinnguoidung/dangnhap.html')


# def dang_nhap(request):
#     if request.method == "POST":
#         mand = request.POST.get("username")
#         matkhau = request.POST.get("password")
#
#         try:
#             user = NguoiDung.objects.get(MAND=mand, MATKHAU=matkhau)
#             # Lưu thông tin vào session
#             request.session['id'] = user.id
#             request.session['username'] = user.MAND
#             request.session['ten'] = user.TENND
#             request.session['phanquyen'] = user.PHANQUYEN
#
#             return redirect("thongtinnguoidung:trangchu.html")  # Thay bằng trang bạn muốn chuyển đến
#
#         except NguoiDung.DoesNotExist:
#             messages.error(request, "Tên đăng nhập hoặc mật khẩu không đúng.")
#             return redirect("thongtinnguoidung:dangnhap.html")
#
#     return render(request, "thongtinnguoidung/dangnhap.html")

# Đăng nhập
def dang_nhap(request):
    if request.method == "POST":
        mand = request.POST.get("username")
        matkhau = request.POST.get("password")

        try:
            user = NguoiDung.objects.get(MAND=mand, MATKHAU=matkhau)
            request.session['id'] = user.id
            request.session['username'] = user.MAND
            request.session['ten'] = user.TENND
            request.session['phanquyen'] = user.PHANQUYEN
            return redirect("thongtinnguoidung:trangchu.html")

        except NguoiDung.DoesNotExist:
            messages.error(request, "Tên đăng nhập hoặc mật khẩu không đúng.")

    return render(request, "thongtinnguoidung/dangnhap.html")


def dang_xuat(request):
    request.session.flush()
    return redirect("thongtinnguoidung:dangnhap.html")

# def dang_xuat(request):
#     logout(request)
#     return redirect("thongtinnguoidung:dangnhap.html")

# def trang_chu(request):
#     return render(request, "thongtinnguoidung/base.html")

# Hàm kiểm tra quyền
def kiem_tra_quyen(request, quyen):
    phanquyen_str = request.session.get('phanquyen', '')
    quyen_list = phanquyen_str.split(';')
    return quyen in quyen_list

# Trang chủ
def trang_chu(request):
    if not request.session.get('id'):
        return redirect("thongtinnguoidung:dangnhap.html")

    if not kiem_tra_quyen(request, 'btDieuXe'):
        return redirect("thongtinnguoidung:dangnhap.html")

    return render(request, "thongtinnguoidung/base.html")