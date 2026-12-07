"""Short standalone solution for the Topic E assignment."""
import numpy as np

A = np.array([[4, 1], [0, 2]], dtype=float)
eigenvalues, eigenvectors = np.linalg.eig(A)
P = eigenvectors
D = np.diag(eigenvalues)
P_inverse = np.linalg.inv(P)
reconstructed_A = P @ D @ P_inverse

print("Input matrix A:")
print(A)
print("\nEigenvalues:")
print(eigenvalues)
print("\nEigenvectors (columns of P):")
print(eigenvectors)
print("\nP:")
print(P)
print("\nD:")
print(D)
print("\nP inverse:")
print(P_inverse)
print("\nReconstructed matrix P @ D @ P inverse:")
print(reconstructed_A)
print("\nVerification successful:", np.allclose(A, reconstructed_A))
