import numpy as np

matrix_a = np.array([[1, 2, 3], [4, 5, 6]])
matrix_b = np.array([[7, 8, 9], [1, 2, 3]])

print("Matrix A:\n", matrix_a)
print("Matrix B:\n", matrix_b)
print("Addition:\n", matrix_a + matrix_b)
print("Subtraction:\n", matrix_a - matrix_b)
print("Element-wise Multiplication:\n", matrix_a * matrix_b)
print("Transpose of A:\n", matrix_a.T)
print("Matrix Multiplication (A x B^T):\n", np.dot(matrix_a, matrix_b.T))
