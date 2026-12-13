# Kịch bản video – Bài 1: Hồi quy tuyến tính (giá nhà)

Mốc thời gian là gần đúng.

| Thời điểm | Lời đọc / phụ đề |
| --- | --- |
| 00:00 | Bài một: hồi quy tuyến tính. Máy học từ dữ liệu như thế nào? Ví dụ: dự đoán giá nhà. |
| 00:06 | Đây là dữ liệu của 10 căn hộ đã bán: diện tích và giá bán. |
| 00:12 | Câu hỏi: một căn hộ 95 m² thì nên có giá khoảng bao nhiêu? |
| 00:17 | Ý tưởng: tìm một đường thẳng đi gần các điểm nhất. |
| 00:21 | Giá = w × diện tích + b. w là giá mỗi m², b là phần giá cố định. |
| 00:26 | Có vô số đường thẳng. Máy phải tự tìm ra w và b tốt nhất. |
| 00:30 | Bắt đầu: máy đoán bừa một đường thẳng. |
| 00:33 | Khoảng cách từ mỗi điểm đến đường thẳng chính là lỗi (màu đỏ). |
| 00:37 | Lấy trung bình bình phương các lỗi, ta được loss. Loss càng nhỏ càng tốt. |
| 00:42 | Mỗi vòng: đoán, đo loss, rồi chỉnh w và b một bước nhỏ để loss giảm. |
| 00:49 | Cách chỉnh này gọi là gradient descent: luôn đi xuống dốc của loss. |
| 00:56 | Loss giảm dần, đường thẳng ngày càng khớp với dữ liệu. |
| 01:02 | Sau 1000 vòng: w ≈ 45,4 tr/m², b ≈ 0,35 tỷ. |
| 01:07 | Máy đã học xong, ta dùng đường thẳng để định giá. |
| 01:12 | Căn hộ 95 m² → dự đoán khoảng 4,7 tỷ đồng. |
| 01:17 | Toàn bộ ý tưởng chỉ khoảng một chục dòng Python với NumPy. |
| 01:24 | Ba bước trong vòng lặp: đoán, đo lỗi, chỉnh. Lặp lại 1000 lần. |
| 01:29 | Bạn có thể chạy thử ngay trên Google Colab. |
| 01:34 | Đó chính là cách máy học từ dữ liệu. |
| 01:39 | Hồi quy tuyến tính là mô hình Machine Learning đơn giản nhất. |
