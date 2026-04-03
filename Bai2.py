import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Khai báo lại scores
scores = np.array([
    [7.5, 8.0, 6.5, 9.0],
    [6.0, 7.0, 7.5, 8.0],
    [8.5, 9.0, 8.0, 9.5],
    [5.5, 6.0, 6.5, 7.0],
    [9.0, 8.5, 9.5, 8.0]
])

print("\n" + "=" * 60)
print("BÀI 2: CHUẨN HÓA DỮ LIỆU BẰNG BROADCASTING")
print("=" * 60)
 
# 1. Vector trung bình từng môn
mean_col = np.mean(scores, axis=0)
print("Trung bình từng môn:", np.round(mean_col, 4))
 
# 2. Vector độ lệch chuẩn từng môn
std_col = np.std(scores, axis=0)
print("Độ lệch chuẩn từng môn:", np.round(std_col, 4))
 
# 3. Chuẩn hóa Z-score bằng broadcasting (scores - mean_col) / std_col
#    Broadcasting tự động áp mean_col và std_col cho từng hàng
z_scores = (scores - mean_col) / std_col
print("\nMa trận Z-score (làm tròn 2 chữ số):\n", np.round(z_scores, 2))
 
# 5. Kiểm tra trung bình cột sau chuẩn hóa (phải ≈ 0)
print("TB các cột sau chuẩn hóa Z-score:", np.round(np.mean(z_scores, axis=0), 10))
 
# Mở rộng: Chuẩn hóa Min-Max về [0, 1]
min_col = np.min(scores, axis=0)
max_col = np.max(scores, axis=0)
minmax_scores = (scores - min_col) / (max_col - min_col)
print("\nMin-Max [0, 1]:\n", np.round(minmax_scores, 4))