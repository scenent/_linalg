import numpy as np
u = np.array([3, 1, 0])
v = np.array([1, 3, 2])
cross_product = np.cross(u, v)
squared_length = np.dot(cross_product, cross_product)
area = np.linalg.norm(cross_product)

print("u cross v : ", cross_product)
print(f"넓이의 제곱 = {squared_length}")
print(f"평행사변형의 넓이 = {area:.6f}")


A = np.array([-1, 2, 0])
B = np.array([2, 1, 3])
C = np.array([1, 1, -1])

u = B - A
v = C - A

cross_product = np.cross(u, v)

parallelogram_area = np.linalg.norm(cross_product)

triangle_area = parallelogram_area / 2

print("u = ", u)
print("v = ", v)
print("u cross v = ", cross_product)
print(f"평행사변형 = {parallelogram_area}")
print(f"삼각형 = {triangle_area:.6f}")
