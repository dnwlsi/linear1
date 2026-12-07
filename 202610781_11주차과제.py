import numpy as np


# 실습 7-1
A = np.array([
    [2, 3],
    [3, -6]
])

print(np.poly(A))
print(np.linalg.eigvals(A))


# 실습 7-2
A = np.array([
    [3, 2],
    [3, -2]
])

eigenvalues, X = np.linalg.eig(A)
lambda_ = np.diag(eigenvalues)

print("X =")
print(X)

print("lambda =")
print(lambda_)


# 실습 7-3
A = np.array([
    [3, -1, -1],
    [-12, 0, 5],
    [4, -2, -1]
])

eigenvalues, X = np.linalg.eig(A)
lambda_ = np.diag(eigenvalues)

print("X =")
print(X)

print("lambda =")
print(lambda_)


# 실습 7-4
A = np.array([
    [0, 0, 0],
    [0, 2, 5],
    [0, 0, -1]
])

print(np.linalg.eigvals(A))


B = np.array([
    [4, 0, 0],
    [0, 0, 0],
    [1, 0, -3]
])

print(np.linalg.eigvals(B))