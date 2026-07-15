class Sach:
    def __init__(self, ten, tac_gia, nam_xuat_ban):
        self.ten = ten
        self.tac_gia = tac_gia
        self.nam_xuat_ban = nam_xuat_ban
        self.da_muon = False  # Trạng thái sách

    def __str__(self):
        trang_thai = "Đã mượn" if self.da_muon else "Sẵn có"
        return f"Sách: {self.ten:20} | Tác giả: {self.tac_gia:15} | Năm: {self.nam_xuat_ban} | [{trang_thai}]"

class ThuVien:
    def __init__(self):
        self.danh_sach_sach = []

    def them_sach(self, sach):
        self.danh_sach_sach.append(sach)
        print(f"Đã thêm sách: {sach.ten}")

    def hien_thi_sach(self):
        print("\n--- DANH MỤC SÁCH TRONG THƯ VIỆN ---")
        if not self.danh_sach_sach:
            print("Thư viện hiện đang trống.")
        for s in self.danh_sach_sach:
            print(s)
        print("------------------------------------\n")

    def muon_sach(self, ten_sach):
        for s in self.danh_sach_sach:
            if s.ten.lower() == ten_sach.lower():
                if not s.da_muon:
                    s.da_muon = True
                    print(f"Chúc mừng! Bạn đã mượn thành công cuốn: {s.ten}")
                    return
                else:
                    print(f"Rất tiếc! Cuốn '{s.ten}' đã có người mượn rồi.")
                    return
        print(f"Không tìm thấy sách có tên: {ten_sach}")

    def tra_sach(self, ten_sach):
        for s in self.danh_sach_sach:
            if s.ten.lower() == ten_sach.lower():
                if s.da_muon:
                    s.da_muon = False
                    print(f"Bạn đã trả lại cuốn: {s.ten}. Cảm ơn bạn!")
                    return
                else:
                    print(f"Sách '{s.ten}' hiện đang ở trong thư viện rồi, không cần trả.")
                    return
        print(f"Sách này không thuộc về thư viện này.")

# --- CHƯƠNG TRÌNH CHÍNH ---

# 1. Tạo thư viện và thêm sách
my_lib = ThuVien()
s1 = Sach("Dế Mèn Phiêu Lưu Ký", "Tô Hoài", 1941)
s2 = Sach("Lão Hạc", "Nam Cao", 1943)
s3 = Sach("Số Đỏ", "Vũ Trọng Phụng", 1936)

my_lib.them_sach(s1)
my_lib.them_sach(s2)
my_lib.them_sach(s3)

# 2. Hiển thị danh sách sách ban đầu
my_lib.hien_thi_sach()

# 3. Thử nghiệm mượn sách
my_lib.muon_sach("Lão Hạc")
my_lib.muon_sach("Lão Hạc") # Thử mượn lại lần nữa để xem thông báo

# 4. Hiển thị lại sau khi mượn
my_lib.hien_thi_sach()

# 5. Thử nghiệm trả sách
my_lib.tra_sach("Lão Hạc")

# 6. Hiển thị kết quả cuối cùng
my_lib.hien_thi_sach()