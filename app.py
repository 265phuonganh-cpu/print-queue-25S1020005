GIA_TRANG = 1200
TRANG_TOI_DA = 20
giay_con = 30

hang_doi = []  # mỗi lệnh in: {"ma_sv": ..., "so_trang": ...}, theo thứ tự gửi


def gui_lenh_in(ma_sv, so_trang):
    """Them lenh in vao cuoi hang doi. False neu so trang ngoai 1..TRANG_TOI_DA hoac sinh vien dang co lenh cho."""
    if so_trang < 1 or so_trang > TRANG_TOI_DA:
        return False
    for lenh in hang_doi:
        if lenh["ma_sv"] == ma_sv:
            return False
    hang_doi.append({"ma_sv": ma_sv, "so_trang": so_trang})
    return True


def xem_hang_doi():
    pass


def in_tiep():
    pass


if __name__ == "__main__":
    print("Hàng đợi in phòng máy")