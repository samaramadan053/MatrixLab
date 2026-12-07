"""Numerical tools for explaining 2x2 diagonalization."""
from dataclasses import dataclass
from typing import Optional

import numpy as np


@dataclass
class DiagonalizationResult:
    diagonalizable: bool
    message: str
    eigenvalues: np.ndarray
    eigenvectors: np.ndarray
    P: Optional[np.ndarray] = None
    D: Optional[np.ndarray] = None
    P_inverse: Optional[np.ndarray] = None
    reconstructed: Optional[np.ndarray] = None
    error: Optional[float] = None

    def figure(self):
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(7, 4), facecolor="#0f1728")
        ax.set_facecolor("#0f1728")
        ax.axhline(0, color="#52627b", linewidth=.8)
        ax.axvline(0, color="#52627b", linewidth=.8)
        colors = ["#58d6c1", "#f6bd60"]
        for index, (value, vector) in enumerate(zip(self.eigenvalues, self.eigenvectors.T)):
            color = colors[index % len(colors)]
            end = vector / max(np.linalg.norm(vector), 1e-12)
            image = self.P @ np.diag(self.eigenvalues) @ np.linalg.inv(self.P) @ end
            ax.quiver(0, 0, *end, color=color, angles="xy", scale_units="xy", scale=1, width=.012, label=f"v{index+1} direction")
            ax.quiver(0, 0, *image, color=color, alpha=.5, angles="xy", scale_units="xy", scale=1, width=.008, label=f"A v{index+1} (λ={value:.3g})")
        ax.set_xlim(-1.5, 1.5); ax.set_ylim(-1.5, 1.5); ax.set_aspect("equal")
        ax.grid(alpha=.12); ax.tick_params(colors="#b9c5d6")
        ax.legend(facecolor="#172238", labelcolor="#e7edf7", fontsize=8)
        for spine in ax.spines.values(): spine.set_color("#34425a")
        fig.tight_layout()
        return fig


def diagonalize(matrix, tolerance: float = 1e-8) -> DiagonalizationResult:
    """Find real eigensystem and verify A=PDP^-1, handling defective cases."""
    A = np.asarray(matrix, dtype=float)
    if A.shape != (2, 2):
        raise ValueError("MatrixLab accepts a 2 by 2 matrix.")
    if not np.isfinite(A).all():
        raise ValueError("Matrix entries must be finite numbers.")
    values, vectors = np.linalg.eig(A)
    if np.max(np.abs(values.imag)) > tolerance or np.max(np.abs(vectors.imag)) > tolerance:
        return DiagonalizationResult(False, "This real-valued studio found complex eigenvalues; a real diagonalization is unavailable.", values, vectors)
    values, vectors = values.real, vectors.real
    order = np.argsort(values)[::-1]
    values, vectors = values[order], vectors[:, order]
    if np.linalg.matrix_rank(vectors, tol=tolerance) < 2:
        return DiagonalizationResult(False, "The eigenvectors are linearly dependent, so P is singular and this matrix is not diagonalizable.", values, vectors)
    P = vectors
    D = np.diag(values)
    P_inverse = np.linalg.inv(P)
    reconstructed = P @ D @ P_inverse
    error = float(np.max(np.abs(A - reconstructed)))
    ok = error <= tolerance * max(1., float(np.max(np.abs(A))))
    return DiagonalizationResult(ok, "A = P D P⁻¹ verified within tolerance." if ok else "Numerical reconstruction exceeded the selected tolerance.", values, vectors, P, D, P_inverse, reconstructed, error)


def format_matrix(matrix) -> str:
    return np.array2string(np.asarray(matrix), precision=5, suppress_small=True, floatmode="maxprec_equal")
