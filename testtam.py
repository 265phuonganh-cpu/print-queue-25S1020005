import app
print(app.gui_lenh_in("SV1", 20))  # True
print(app.gui_lenh_in("SV1", 5))   # False (đang có lệnh chờ)
print(app.gui_lenh_in("SV2", 0))   # False
print(app.gui_lenh_in("SV2", 21))  # False
print(app.gui_lenh_in("SV2", 20))  # True
print(app.xem_hang_doi())          # 40
print(app.in_tiep())               # 20 * GIA_TRANG = 24000
print(app.giay_con)                # 10
print(app.in_tiep())               # -1 (không đủ giấy), hàng đợi giữ nguyên