import numpy as np
u = np.array([4, 1, 1])
v = np.array([2, 1, 0])
u1, u2, u3 = u
v1, v2, v3 = v

c1 = u2 * v3 - u3 * v2
c2 = -(u1 * v3 - u3 * v1)
c3 = u1 * v2 - u2 * v1

result = np.array([c1, c2, c3])

print("i : ", c1)
print("j : ", c2)
print("k : ", c3)
print("u cross v : ", result)

reference = np.cross(u, v)
print("numpy :", reference)
print("equal? ", np.allclose(result, reference))

print("u dot (u cross v) : ", np.dot(u, result))
print("v dot (u cross v) : ", np.dot(v, result))
