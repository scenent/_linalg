import numpy as np

u = np.array([2, -4])
v = np.array([4, 2])

dot_uv = np.dot(u, v)
print("u dot v = ", dot_uv)

if np.isclose(dot_uv, 0):
    print("직교합니다")
else:
    print("직교하지 않습니다.")


norm_product = np.linalg.norm(u) * np.linalg.norm(v)

if norm_product > 0:
    cos_theta = dot_uv / norm_product
    theta = np.degrees(np.arccos(np.clip(cos_theta, -1, 1)))
    print(f"두 벡터의 사잇각 = {theta:.2f}도")
else:
    print("영벡터가 포함되면, 사잇각이 정의되지 않습니다.")
