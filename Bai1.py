import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import pandas as pd

print("=" * 60)
print("BÀI 1: THỐNG KÊ MÔ TẢ TRÊN DỮ LIỆU ĐIỂM SINH VIÊN")
print("=" * 60)
 
# Ma trận điểm: 5 sinh viên x 4 môn học
scores = np.array([
    [7.5, 8.0, 6.5, 9.0],
    [6.0, 7.0, 7.5, 8.0],
    [8.5, 9.0, 8.0, 9.5],
    [5.5, 6.0, 6.5, 7.0],
    [9.0, 8.5, 9.5, 8.0]
])
 
# 1. In ma trận điểm
print("Ma trận điểm (5 SV x 4 môn):\n", scores)
 
# 2. Điểm trung bình toàn bộ
print("\nĐiểm trung bình toàn bộ:", np.mean(scores))
 
# 3. Điểm trung bình từng sinh viên (axis=1: tính theo hàng)
print("Điểm trung bình từng sinh viên:", np.mean(scores, axis=1))
 
# 4. Điểm trung bình từng môn (axis=0: tính theo cột)
print("Điểm trung bình từng môn:", np.mean(scores, axis=0))
 
# 5. Điểm cao nhất và thấp nhất
print("Điểm cao nhất:", np.max(scores))
print("Điểm thấp nhất:", np.min(scores))
 
# 6. Độ lệch chuẩn theo từng môn
print("Độ lệch chuẩn từng môn:", np.round(np.std(scores, axis=0), 4))
 
# 7. Sinh viên có điểm trung bình cao nhất
avg_students = np.mean(scores, axis=1)
best_student = np.argmax(avg_students)
print(f"Sinh viên có điểm TB cao nhất: SV{best_student + 1} (vị trí {best_student}), TB = {avg_students[best_student]:.2f}")