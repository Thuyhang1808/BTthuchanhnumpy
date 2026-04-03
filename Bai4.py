import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import pandas as pd

print("\n" + "=" * 60)
print("BÀI 4: ĐẠI SỐ TUYẾN TÍNH CƠ BẢN")
print("=" * 60)
 
A = np.array([[2, 1], [1, 3]])
B = np.array([[4, 2], [1, 5]])
 
# 1. A + B
print("A + B =\n", A + B)
 
# 2. A - B
print("A - B =\n", A - B)
 
# 3. Tích ma trận A @ B
print("A @ B =\n", A @ B)
 
# 4. Định thức của A
det_A = np.linalg.det(A)
print(f"det(A) = {det_A:.4f}")
 
# 5. Ma trận nghịch đảo của A
inv_A = np.linalg.inv(A)
print("A^-1 =\n", np.round(inv_A, 4))
 
# 6. Giải hệ: 2x + y = 5,  x + 3y = 7
b = np.array([5, 7])
solution = np.linalg.solve(A, b)
print(f"Nghiệm: x = {solution[0]:.4f}, y = {solution[1]:.4f}")
 
# Mở rộng: Kiểm tra nghiệm
check = A @ solution
print("Kiểm tra A@x =", np.round(check, 4), "== b =", b, "→", np.allclose(check, b))
# Ghi chú: Ma trận không khả nghịch khi det(A) = 0 (các hàng phụ thuộc tuyến tính)