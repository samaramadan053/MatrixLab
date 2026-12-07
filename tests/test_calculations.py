import unittest

import numpy as np

from matrixlab.calculations import diagonalize
from matrixlab.reports import build_report, _python_code


class DiagonalizationTests(unittest.TestCase):
    def test_assignment_example_reconstructs(self):
        A = np.array([[4, 1], [0, 2]], dtype=float)
        result = diagonalize(A)
        self.assertTrue(result.diagonalizable)
        self.assertTrue(np.allclose(result.eigenvalues, [4, 2]))
        self.assertTrue(np.allclose(result.P @ result.D @ result.P_inverse, A))
        self.assertLess(result.error, 1e-10)

    def test_defective_matrix_is_reported(self):
        result = diagonalize([[1, 1], [0, 1]])
        self.assertFalse(result.diagonalizable)
        self.assertIn("linearly dependent", result.message)

    def test_complex_eigenvalues_are_reported(self):
        result = diagonalize([[0, -1], [1, 0]])
        self.assertFalse(result.diagonalizable)
        self.assertIn("complex", result.message)

    def test_rejects_wrong_shape_and_non_finite(self):
        with self.assertRaises(ValueError):
            diagonalize([[1, 2, 3], [4, 5, 6]])
        with self.assertRaises(ValueError):
            diagonalize([[1, float("nan")], [0, 1]])

    def test_pdf_report_is_generated(self):
        A = np.array([[4, 1], [0, 2]], dtype=float)
        result = diagonalize(A)
        pdf = build_report(A, result, "[Enter full name]", "[Enter student ID]", "A is reconstructed successfully.")
        self.assertTrue(pdf.startswith(b"%PDF"))
        self.assertGreater(len(pdf), 1500)

    def test_exported_code_matches_the_selected_matrix_and_compiles(self):
        matrix = np.array([[3, 0], [1, 2]], dtype=float)
        source = _python_code(matrix)
        compile(source, "exported_report_code.py", "exec")
        self.assertIn("[[3., 0.],", source)
        self.assertIn("[1., 2.]]", source)


if __name__ == "__main__":
    unittest.main()
