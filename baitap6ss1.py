import random

# =========================
# NHẬP THÔNG TIN BỆNH NHÂN
# =========================

ten = input("Nhập tên bệnh nhân: ")
gioi_tinh = input("Nhập giới tính: ")

# ép kiểu int
nam_sinh = int(input("Nhập năm sinh: "))

dien_thoai = input("Nhập số điện thoại: ")
email = input("Nhập email: ")
trieu_chung = input("Nhập triệu chứng ban đầu: ")

# ép kiểu float
chi_phi = float(input("Nhập chi phí khám: "))


# =========================
# TẠO MÃ BỆNH NHÂN
# =========================

so_ngau_nhien = random.randint(100, 999)

ma_benh_nhan = "BN" + str(nam_sinh) + str(so_ngau_nhien)


# =========================
# HIỂN THỊ THẺ BỆNH NHÂN
# =========================

print("\n--- THẺ BỆNH NHÂN ---")

print("Mã BN      :", ma_benh_nhan)

print("\nTên        :", ten, "(" + type(ten).__name__ + ")")
print("Giới tính  :", gioi_tinh, "(" + type(gioi_tinh).__name__ + ")")
print("Năm sinh   :", nam_sinh, "(" + type(nam_sinh).__name__ + ")")
print("Điện thoại :", dien_thoai, "(" + type(dien_thoai).__name__ + ")")
print("Email      :", email, "(" + type(email).__name__ + ")")
print("Triệu chứng:", trieu_chung, "(" + type(trieu_chung).__name__ + ")")
print("Chi phí    :", chi_phi, "VND", "(" + type(chi_phi).__name__ + ")")