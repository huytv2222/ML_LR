"""Chủ đề 1 – Hồi quy tuyến tính: dự đoán giá căn hộ theo diện tích.
Chỉ dùng NumPy. Chạy: python hoi_quy_gia_nha.py  (hoặc dán vào Google Colab)
Dữ liệu là số liệu minh họa, không phải giá thị trường thật.
"""
import numpy as np

dien_tich = np.array([35, 45, 50, 60, 68, 75, 82, 90, 105, 120])   # m²
gia = np.array([1.9, 2.4, 2.6, 3.1, 3.4, 3.7, 4.2, 4.4, 5.2, 5.7])  # tỷ đồng
x = dien_tich / 100              # đổi sang đơn vị 100 m² để số nhỏ, học nhanh hơn

w, b, lr = 0.0, 0.0, 0.5
for vong in range(1000):
    du_doan = w * x + b              # 1. đoán
    loi = du_doan - gia              # 2. đo lỗi
    loss = np.mean(loi ** 2)
    w -= lr * 2 * np.mean(loi * x)   # 3. chỉnh w
    b -= lr * 2 * np.mean(loi)       #    chỉnh b
    if vong in (0, 10, 50, 100, 999):
        print(f"vòng {vong:4d}: loss = {loss:.4f}  w = {w/100*1000:.1f} triệu/m²  b = {b:.2f} tỷ")

print(f"\nGiá mỗi m²  : {w / 100 * 1000:.1f} triệu đồng")
print(f"Phần cố định: {b:.2f} tỷ đồng")
print(f"Căn 95 m²   : khoảng {w * 0.95 + b:.1f} tỷ đồng")

# So sánh với nghiệm chính xác (bình phương tối thiểu)
w_ls, b_ls = np.polyfit(x, gia, 1)
print(f"Nghiệm chính xác: w = {w_ls/100*1000:.1f} triệu/m², b = {b_ls:.2f} tỷ")
