# 2.Phân tích và thiết kế
# - Input: Cần 3 biến (Họ tên, Mã bệnh án, Khoa khám). Tất cả đều chứa ký tự văn bản nên dùng luôn kiểu chuỗi (str) mặc định của hàm input(), không cần ép kiểu
# - Output: in ra một chuỗi duy nhất ghép từ các biến trên theo đúng định dạng đề bài
# - Giải pháp: Dùng hàm input() để nhập liệu. Dùng hàm print() kết hợp f-string (f"...") để nhúng trực tiếp biến vào chuỗi, tránh lỗi thừa dấu cách khi dùng dấu phẩy
# - Mã giả (Pseudocode):
#     Bước 1: In tiêu đề
#     Bước 2: Nhập ho_ten, ma_ba, khoa_kham
#     Bước 3: In ra màn hình định dạng "Bệnh nhân: {ho_ten} - Mã BA: {ma_ba} - Chuyển tới: {khoa_kham}"

# 2. Code:

print("=== HỆ THỐNG TIẾP NHẬN BỆNH ÁN ===")
ho_ten = input("Nhập họ và tên bệnh nhân: ")
ma_ba = input("Nhập mã bệnh án (VD: BN1024): ")
khoa_kham = input("Nhập Khoa/Phòng khám chỉ định: ")
print("\n--- TẠO PHIẾU KHÁM BỆNH THÀNH CÔNG ---")
print(f"Bệnh nhân: {ho_ten} - Mã BA: {ma_ba} - Chuyển tới: {khoa_kham}")