from datetime import timezone, datetime, date
from django.shortcuts import render, redirect, get_object_or_404
from pyexpat.errors import messages
from .models import NhanVien, PHONGBAN, DieuXe, Xe
from django.utils import timezone
from django.http import JsonResponse
from thongtinnguoidung.decorators import nocache
import calendar

# Create your views here.

# Hàm kiểm tra quyền
def kiem_tra_quyen(request, quyen):
    phanquyen_str = request.session.get('phanquyen', '')
    quyen_list = phanquyen_str.split(';')
    return quyen in quyen_list

@nocache
def danhsach_dieuxe(request):
    if not request.session.get('id'):
        return redirect("thongtinnguoidung:dangnhap.html")

    if not kiem_tra_quyen(request, 'btDieuXe'):
        return redirect("thongtinnguoidung:dangnhap.html")

    ngay_thang_nam = timezone.now().strftime("%Y-%m-%d")
    thang_nam = timezone.now().strftime("%Y-%m")
    # Lấy tháng năm từ GET nếu có
    thang_nam = request.GET.get('thang_nam', thang_nam)
    # Tách tháng và năm
    try:
        year, month = map(int, thang_nam.split('-'))
    except ValueError:
        year, month = timezone.now().year, timezone.now().month  # fallback nếu sai định dạng


    # Xử lý string trong số công lệnh, ví dụ 001/24
    year_suffix = datetime.now().year % 100
    sos = DieuXe.objects.filter(SO__endswith=f"/{year_suffix}").values_list("SO", flat=True)
    max_number = 0
    for so in sos:
        try:
            num = int(so.strip().split('/')[0])  # lấy phần "098"
            if num > max_number:
                max_number = num
        except:
            continue
    new_so = f"{max_number + 1:04d}/{year_suffix}"
    # Kết thúc Xử lý string trong số công lệnh, ví dụ 001/24

    ds_xe = Xe.objects.all ()
    ds_nv = NhanVien.objects.all ()
    ds_phong = PHONGBAN.objects.filter(ID__gt=19)
    danhsach = DieuXe.objects.filter(TAMUNG=False,NGAY__year=year,NGAY__month=month).order_by('-NGAY')
    return render(request, 'quanlyxangxe/ds_lenhdieuxe.html',{'danhsach': danhsach,'ds_phong': ds_phong,
                                                       'ds_xe': ds_xe,'ds_nv': ds_nv, 'so_max':new_so, 'thang_nam':thang_nam,
                                                       'ngay_thang_nam':ngay_thang_nam,})

def them_dieuxe(request):
    if request.method == 'POST':
        soconglenh = request.POST.get('SO')
        id_xe = request.POST.get('ID_XE')
        id_phong = request.POST.get('ID_PHONG')
        id_nv_lanhdao = request.POST.get('ID_NV')
        ngaylap = request.POST.get('NGAY')
        cong_viec = request.POST.get('CONGVIEC')
        noi_cong_tac = request.POST.get('NOIDEN')
        ngay_di = request.POST.get('NGAYDI')
        ngay_den = request.POST.get('NGAYDEN')
        so_km_dau = request.POST.get('KMDAU')
        so_km_cuoi = request.POST.get('KMCUOI')
        so_km = request.POST.get('SOKM')
        so_nhien_lieu = request.POST.get('SONHIENLIEU')

        DieuXe.objects.create(
            NGAY=ngaylap,
            SO=soconglenh,
            ID_XE_id=id_xe,
            ID_PHONG_id=id_phong,
            ID_NV_id=id_nv_lanhdao,
            NOIDEN=noi_cong_tac,
            CONGVIEC=cong_viec,
            NGAYDI = ngay_di,
            NGAYDEN = ngay_den,
            DAU = so_km_dau,
            DUOI = so_km_cuoi,
            SOKM = so_km,
            NHIENLIEU = so_nhien_lieu,
        )
        return redirect('quanlyxangxe:danhsach_dieuxe')
    return render(request, 'quanlyxangxe/them_dieuxe.html', )

def capnhat_dieuxe(request):
    if request.method == 'POST':
        action = request.POST.get("action")
        if action == "save":
            dx = get_object_or_404(DieuXe, pk=request.POST.get('id'))
            dx.NGAY = request.POST.get('ngay')
            dx.SO = request.POST.get('soconglenh')
            xe_id = request.POST.get('ID_XE')
            if xe_id:
                dx.ID_XE = get_object_or_404(Xe, pk=xe_id)
            phong_id = request.POST.get('ID_PHONG')
            if phong_id:
                dx.ID_PHONG = get_object_or_404(PHONGBAN, pk=phong_id)
            lanhdao_id = request.POST.get('ID_NV')
            if lanhdao_id:
                dx.ID_NV = get_object_or_404(NhanVien, pk=lanhdao_id)
            else:
                dx.ID_NV = None
            dx.NOIDEN = request.POST.get('noiden')
            dx.CONGVIEC = request.POST.get('congviec')
            dx.NGAYDI = request.POST.get('tungay')
            dx.NGAYDEN = request.POST.get('denngay')
            dx.DAU = request.POST.get('kmdau')
            dx.DUOI = request.POST.get('kmcuoi')
            dx.SOKM = request.POST.get('sokm')
            dx.NHIENLIEU = request.POST.get('sonhienlieu')
            dx.TAMUNG = 0
            dx.save()
        elif action == "delete":
            dx = get_object_or_404(DieuXe, pk=request.POST.get('id'))
            dx.delete()
        return redirect('quanlyxangxe:danhsach_dieuxe')
@nocache
def danhsach_tamung(request):
    if not request.session.get('id'):
        return redirect("thongtinnguoidung:dangnhap.html")

    if not kiem_tra_quyen(request, 'btDieuXe'):
        return redirect("thongtinnguoidung:dangnhap.html")

    ngay_thang_nam = timezone.now().strftime("%Y-%m-%d")
    thang_nam = request.GET.get("thang_nam")
    tamung_list = []
    new_so = []
    today_str = []
    ds_nv = []
    ds_xe = []
    if thang_nam:
    # thang_nam = request.GET.get("thang_nam", timezone.now().strftime("%m/%Y"))
    # thang_nam = timezone.now().strftime("%Y-%m")
    # Lấy tháng năm từ GET nếu có
    # thang_nam = request.GET.get('thang_nam', thang_nam)
    # Tách tháng và năm
        try:
            month, year = map(int, thang_nam.split('/'))

        except ValueError:
            year, month = timezone.now().year, timezone.now().month  # fallback nếu sai định dạng

        ds_nv = NhanVien.objects.all()
        ds_xe = Xe.objects.select_related('ID_NV').all()
        today_str = timezone.now().strftime("%Y-%m-%d")
        year_suffix = datetime.now().year % 100
        sos = DieuXe.objects.filter(SO__endswith=f"/{year_suffix}").values_list("SO", flat=True)

        max_number = 0
        for so in sos:
            try:
                num = int(so.strip().split('/')[0])  # lấy phần "098"
                if num > max_number:
                    max_number = num
            except:
                continue

        new_so = f"{max_number + 1:04d}/{year_suffix}"
        tamung_list = DieuXe.objects.filter(TAMUNG=True,NGAY__year=year,NGAY__month=month).order_by('-NGAY')

    return render(request, 'quanlyxangxe/ds_tamungnhienlieu.html',
                  {'tamung_list': tamung_list,'so_max':new_so, 'ngaythang_hientai':today_str, 'ds_nv': ds_nv,'ds_xe': ds_xe,'thang_nam':thang_nam,
                                                       'ngay_thang_nam':ngay_thang_nam,})


def them_tamung(request):
    if request.method == 'POST':
        dx = DieuXe()
        dx.SO = request.POST.get('cong_lenh')
        dx.NGAY = request.POST.get('ngay_lap')
        dx.ID_XE_id = request.POST.get('xe_id')
        dx.NHIENLIEU = request.POST.get('nhien_lieu')
        nhienlieu_chu = number_to_vietnamese(dx.NHIENLIEU)
        dx.BANGCHU = nhienlieu_chu
        dx.TAMUNG = True
        dx.CONGVIEC = None
        dx.NOIDEN = None
        dx.SOKM = None
        dx.DAU = None
        dx.DUOI = None
        dx.save()

        return redirect('quanlyxangxe:danhsach_tamung')

def capnhat_tamung(request):
    if request.method == 'POST':
        ux_id = request.POST.get("id")
        action = request.POST.get("action")
        if not ux_id:
            messages.error(request, "Thiếu ID cần cập nhật.")
            return redirect('quanlyxangxe:danhsach_tamung')

        ux = get_object_or_404(DieuXe, pk=ux_id)
        if action == "save":
            dx = get_object_or_404(DieuXe, pk=request.POST.get('id'))
            dx.NGAY = request.POST.get('ngay')
            dx.SO = request.POST.get('soconglenh')
            dx.ID_XE.ID = request.POST.get('idxe')
            dx.NHIENLIEU = request.POST.get('sonhienlieu')
            dx.save()
        elif action == "delete":
            dx = get_object_or_404(DieuXe, pk=request.POST.get('id'))
            dx.delete()

        return redirect('quanlyxangxe:danhsach_tamung')
@nocache
def baocaothongke(request):
    if not request.session.get('id'):
        return redirect("thongtinnguoidung:dangnhap.html")

    if not kiem_tra_quyen(request, 'btDieuXe'):
        return redirect("thongtinnguoidung:dangnhap.html")

    return render(request, 'quanlyxangxe/base_baocao_xangxe.html')

def danhsach_in_lenhdieuxe(request):
    # return render(request, 'quanlyxangxe/baocao_lenhdieuxe.html')
    today = timezone.now()
    thang_nam_hientai = today.strftime("%Y-%m")

    # Nếu có chọn tháng năm
    thang_nam = request.GET.get('ngaythang_hientai', thang_nam_hientai)
    try:
        year, month = map(int, thang_nam.split('-'))
    except ValueError:
        year, month = today.year, today.month

    danhsach = DieuXe.objects.filter(TAMUNG=False,
        NGAY__year=year,
        NGAY__month=month
    ).order_by('NGAY')

    return render(request, 'quanlyxangxe/baocao_lenhdieuxe.html', {
        'danhsach': danhsach,
        'ngaythang_hientai': thang_nam,
    })

def danhsach_in_phieucapxang(request):
    # return render(request, 'quanlyxangxe/baocao_phieucapxang.html')
    today = timezone.now()
    thang_nam_hientai = today.strftime("%Y-%m")

    # Nếu có chọn tháng năm
    thang_nam = request.GET.get('ngaythang_hientai', thang_nam_hientai)
    try:
        year, month = map(int, thang_nam.split('-'))
    except ValueError:
        year, month = today.year, today.month

    danhsach = DieuXe.objects.filter(TAMUNG=False,
        NGAY__year=year,
        NGAY__month=month
    ).order_by('NGAY')

    return render(request, 'quanlyxangxe/baocao_phieucapxang.html', {
        'danhsach': danhsach,
        'ngaythang_hientai': thang_nam,
    })

def danhsach_in_nhienlieu(request):
    today = timezone.now()
    thang_now = request.GET.get("month", today.strftime("%m/%Y"))
    # thang_hientai = request.GET.get("month", today.strftime("%Y/%m"))

    id_taixe = request.GET.get("id_taixe")

    # Xử lý lấy thông tin ngày cuối cùng trong tháng "get"
    month_str = request.GET.get("month", today.strftime("%Y/%m"))
    if month_str:
        try:
            # Giả sử định dạng là "mm/yyyy" hoặc "mm-yyyy"
            month, year = map(int, month_str.split("/"))
            first_day = date(year, month, 1)
            last_day = date(year, month, calendar.monthrange(year, month)[1])
            last_day = last_day.day
        except ValueError:
            # Xử lý khi dữ liệu sai định dạng
            month, year = today.month, today.year
            first_day = date(year, month, 1)
            last_day = date(year, month, calendar.monthrange(year, month)[1])
            last_day = last_day.day
    else:
        # Nếu không có dữ liệu, dùng mặc định là hôm nay
        month, year = today.month, today.year
        first_day = date(year, month, 1)
        last_day = date(year, month, calendar.monthrange(year, month)[1])
        last_day = last_day.day

    # month, year = map(int, thang_hientai.split("-"))

    xe_ids = Xe.objects.filter(ID_NV=id_taixe)
    ds_dieuxe = DieuXe.objects.filter(TAMUNG = False,NGAY__year=year, NGAY__month=month, ID_XE__in=xe_ids)
    total_km = sum(int(dx.SOKM) for dx in ds_dieuxe if dx.SOKM is not None and str(dx.SOKM).isdigit())
    total_fuel = sum(int(dx.NHIENLIEU) for dx in ds_dieuxe if dx.NHIENLIEU is not None and str(dx.NHIENLIEU).isdigit())
    so_phieu = ds_dieuxe.count()

    driver = NhanVien.objects.filter(ID=id_taixe).first()
    xe = Xe.objects.filter(ID_NV=id_taixe).first()

    context = {
        'danhsach': ds_dieuxe,
        'tong_km': total_km,
        'tong_nhienlieu': total_fuel,
        'so_phieu': so_phieu,
        'driver': driver,
        'xe': xe,
        'ngay_cuoi_thang': last_day,
        'thang': month,
        'nam': year,
        'month': thang_now,
        'ds_nv': NhanVien.objects.all(),
        'ds_xe': Xe.objects.select_related('ID_NV').all(),
    }
    return render(request, 'quanlyxangxe/baocao_bangke.html', context)

def number_to_vietnamese(n):
    chu_so = ["Không", "Một", "Hai", "Ba", "Bốn", "Năm", "Sáu", "Bảy", "Tám", "Chín"]
    n = int(n)
    def doc_so_hang_chuc(n):
        if n < 10:
            return chu_so[n]
        elif n < 20:
            return "Mười " + (chu_so[n % 10] if n % 10 != 5 else "Lăm")
        else:
            chuc = n // 10
            don_vi = n % 10
            kq = chu_so[chuc] + " Mươi"
            if don_vi == 1:
                kq += " Mốt"
            elif don_vi == 5:
                kq += " Lăm"
            elif don_vi > 0:
                kq += " " + chu_so[don_vi]
            return kq

    if n < 100:
        return doc_so_hang_chuc(n).strip()

    tram = n // 100
    chuc_dv = n % 100
    kq = chu_so[tram] + " trăm"
    if chuc_dv == 0:
        return kq
    else:
        return kq + " " + doc_so_hang_chuc(chuc_dv)