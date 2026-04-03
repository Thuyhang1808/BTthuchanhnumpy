import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import pandas as pd

print("\n" + "=" * 60)
print("BÀI 3: PHÂN TÍCH DOANH THU BẰNG PHÉP TOÁN MA TRẬN")
print("=" * 60)
 
# Ma trận số lượng: 3 sản phẩm x 4 ngày
quantity = np.array([
    [10, 12, 9, 14],
    [5,  7,  8,  6],
    [20, 18, 25, 22]
])
# Vector giá từng sản phẩm
price = np.array([15000, 25000, 10000])
 
# 1. Doanh thu từng sản phẩm theo ngày
#    price.reshape(3,1): broadcast nhân từng hàng với giá tương ứng
revenue = quantity * price.reshape(3, 1)
print("Doanh thu từng sản phẩm theo ngày:\n", revenue)
 
# 2. Tổng doanh thu từng sản phẩm (axis=1: cộng theo cột)
sum_product = np.sum(revenue, axis=1)
print("\nTổng doanh thu từng sản phẩm:", sum_product)
 
# 3. Tổng doanh thu từng ngày (axis=0: cộng theo hàng)
sum_day = np.sum(revenue, axis=0)
print("Tổng doanh thu từng ngày:", sum_day)
 
# 4. Ngày doanh thu cao nhất
print("Ngày doanh thu cao nhất: Ngày", np.argmax(sum_day) + 1)
 
# 5. Tỷ trọng đóng góp từng sản phẩm
ratio = sum_product / np.sum(sum_product)
print("Tỷ trọng doanh thu:", np.round(ratio * 100, 2), "%")