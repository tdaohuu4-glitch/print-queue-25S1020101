GIA_TRANG = 400 # SỬA LẠI theo công thức 200 * (chữ số cuối MSSV +1) 
TRANG_TOI_DA = 20 
giay_con = 30 
 
hang_doi = []  # mỗi lệnh in: {"ma_sv": ..., "so_trang": ...}, theo thứ tự gửi 
 
 
def gui_lenh_in(ma_sv, so_trang):
    if so_trang < 1 or so_trang > TRANG_TOI_DA:
        return False
    for lenh in hang_doi:
        if lenh["ma_sv"] == ma_sv:
            return False
    hang_doi.append({"ma_sv": ma_sv, "so_trang": so_trang})
    return True
 
 
def xem_hang_doi():
    tong_trang = 0
    for stt, lenh in enumerate(hang_doi, start=1):
        print(f"{stt}. {lenh['ma_sv']} - {lenh['so_trang']} trang")
        tong_trang += lenh["so_trang"]
    return tong_trang

 
 
def in_tiep():
    global giay_con
    if not hang_doi:
        return -1
    if giay_con < hang_doi[0]["so_trang"]:
        return -1
    lenh = hang_doi.pop(0)
    giay_con -= lenh["so_trang"]
    return lenh["so_trang"] * GIA_TRANG
 
 
if __name__ == "__main__":
    print("Hàng đợi in phòng máy")
    print("In khi hàng đợi trống:", in_tiep())                  # -1

    print("Gửi SV01 (15 trang):", gui_lenh_in("SV01", 15))      # True
    print("Gửi trùng SV01:", gui_lenh_in("SV01", 5))            # False
    print("Gửi 0 trang:", gui_lenh_in("SV02", 0))               # False
    print("Gửi 25 trang:", gui_lenh_in("SV02", 25))             # False
    print("Gửi SV02 (20 trang):", gui_lenh_in("SV02", 20))      # True

    tong_trang = xem_hang_doi()
    print("Tổng số trang đang chờ in:", tong_trang)             # 35

    print("In lệnh 1 (SV01 - 15 trang):", in_tiep())            # 6000 (15 * 400)
    print("In lệnh 2 (SV02 - 20 trang, thiếu giấy):", in_tiep())  # -1 (giữ nguyên)
    print("Giấy còn lại:", giay_con)                            # 15
    print("Số trang còn chờ sau khi in:", xem_hang_doi())       # 20 (vẫn còn SV02)
