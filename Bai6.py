import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import pandas as pd

print("\n" + "=" * 60)
print("BÀI 6: QUY TRÌNH THU THẬP VÀ CHUẨN HÓA DỮ LIỆU")
print("=" * 60)
 
# Dữ liệu thô
data = {
    "MaSV":         ["SV01","SV02","SV03","SV03","SV05","SV06","SV07","SV08"],
    "Tuoi":         [20, 21, 19, 19, None, 22, 35, 20],
    "GioiTinh":     ["Nam","Nữ","nu","nu","Nam","Nữ","Nam", None],
    "GioTuHoc":     [2.5, 3, None, 4, 2, 10, -1, 3.5],
    "GioMangXaHoi": [4, 5, 3.5, 3.5, 20, 2, 5, None],
    "DiemTB":       [3.1, 2.8, 3.5, 3.5, 2.0, 3.8, 4.5, None]
}
df = pd.DataFrame(data)
 
# 1. Dữ liệu ban đầu
print("Dữ liệu ban đầu:\n", df)
print("\nKích thước:", df.shape)
 
# 2. Kiểm tra giá trị thiếu
print("\nGiá trị thiếu theo cột:\n", df.isnull().sum())
 
# 3. Xóa bản ghi trùng lặp theo MaSV
df = df.drop_duplicates(subset="MaSV")
print(f"\nSau xóa trùng: {df.shape}")
 
# 4. Chuẩn hóa GioiTinh
df["GioiTinh"] = df["GioiTinh"].replace({"nu": "Nữ"})
df["GioiTinh"] = df["GioiTinh"].fillna("Không rõ")
 
# Điền missing bằng trung bình
for col in ["Tuoi", "GioTuHoc", "GioMangXaHoi", "DiemTB"]:
    df[col] = df[col].fillna(df[col].mean())
 
# 5. Phát hiện và thay giá trị bất thường
df.loc[df["Tuoi"] > 30, "Tuoi"]                  = df["Tuoi"].mean()
df.loc[df["GioTuHoc"] < 0, "GioTuHoc"]           = df["GioTuHoc"].mean()
df.loc[df["GioMangXaHoi"] > 12, "GioMangXaHoi"]  = df["GioMangXaHoi"].mean()
df.loc[df["DiemTB"] > 4.0, "DiemTB"]             = df["DiemTB"].mean()
 
print("\nDữ liệu sau làm sạch:\n", df.round(3))
 
# Chuẩn hóa
cols = ["Tuoi", "GioTuHoc", "GioMangXaHoi", "DiemTB"]
 
# Min-Max
df_minmax = df.copy()
for col in cols:
    df_minmax[col] = (df[col] - df[col].min()) / (df[col].max() - df[col].min())
print("\nMin-Max [0,1]:\n", df_minmax[cols].round(4))
 
# Z-score
df_zscore = df.copy()
for col in cols:
    df_zscore[col] = (df[col] - df[col].mean()) / df[col].std()
print("\nZ-score:\n", df_zscore[cols].round(4))
 
# Nhận xét:
# - Min-Max phù hợp khi cần giữ khoảng [0,1], dùng cho mạng nơ-ron, kNN
# - Z-score phù hợp khi dữ liệu phân bố chuẩn, dùng cho SVM, PCA, hồi quy
# - Sau chuẩn hóa, các biến có thang đo khác nhau được đưa về cùng chuẩn
