import numpy as np
import matplotlib.pyplot as plt

# Đặt seed để tái tạo kết quả
np.random.seed(42)

# 1. Tạo 100 bước ngẫu nhiên
steps = np.random.choice([-1, 1], size=100)

# 2. Tính vị trí sau mỗi bước
walk = np.cumsum(steps)

# 3. In 10 giá trị đầu tiên
print("10 vị trí đầu tiên:", walk[:10])

# 5. Vị trí cuối, lớn nhất, nhỏ nhất
print("Vị trí cuối cùng:", walk[-1])
print("Vị trí lớn nhất:", np.max(walk))
print("Vị trí nhỏ nhất:", np.min(walk))

# 4. Vẽ đồ thị
plt.plot(walk)
plt.title("Random Walk 1 chiều")
plt.xlabel("Bước")
plt.ylabel("Vị trí")
plt.grid(True)
plt.show()

# Nâng cao
steps_many = np.random.choice([-1, 1], size=(100, 100))
walks_many = np.cumsum(steps_many, axis=1)
final_positions = walks_many[:, -1]
print("Số walk kết thúc dương:", np.sum(final_positions > 0))
hit_10 = np.any(np.abs(walks_many) >= 10, axis=1)
print("Số walk chạm ngưỡng |10|:", np.sum(hit_10))