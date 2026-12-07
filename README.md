# MatrixLab — Diagonalization Studio

A polished Streamlit learning app for **Topic E: Diagonalization**, based on the Delta University Linear Algebra individual assignment. Assignment Mode presents the required 2×2 example, while Advanced Studio lets you change the entries and inspect a wider range of cases.

## Features

- Interactive 2×2 matrix input and live eigenvalues/eigenvectors.
- P, D, P inverse, and reconstruction P @ D @ P inverse.
- Numerical verification with configurable tolerance.
- Step-by-step characteristic equation and eigenvector explanation.
- Optional eigenvector visualization.
- Assignment PDF export with student-information fields, example, code, output, explanation, and clearly marked spaces for genuine screenshots.
- Standalone short Python script aligned with the assignment.

## Windows setup

1. Install Python 3.10 or later from [python.org](https://www.python.org/downloads/). During setup, enable **Add Python to PATH**.
2. Extract this ZIP to a folder, then open PowerShell in that folder.
3. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, use `\.venv\Scripts\python.exe` in place of `python` for the following commands.

4. Install dependencies and start the web app:

   ```powershell
   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt
   python -m streamlit run app.py
   ```

   Streamlit opens MatrixLab in your browser at `http://localhost:8501`.

## Run the assignment script

```powershell
python diagonalization_example.py
```

The script prints the original matrix, eigenvalues, eigenvectors, P, D, P inverse, reconstructed matrix, and verification result.

## Capture the required screenshots

The assignment requires screenshots from your own code and run. Open `diagonalization_example.py` in your editor and capture the readable code for Screenshot 1. Run it in your terminal and capture the actual output for Screenshots 2 and 3. In Windows, `Win + Shift + S` opens Snipping Tool. The downloadable report intentionally identifies screenshot spaces instead of manufacturing screenshots; paste your genuine captures into a Word document or edit the report before submitting it.

## Run tests

```powershell
python -m unittest discover -s tests -v
```

## Project layout

```text
MatrixLab/
├── app.py
├── diagonalization_example.py
├── matrixlab/
│   ├── calculations.py
│   └── reports.py
├── tests/
│   └── test_calculations.py
├── requirements.txt
└── README.md
```

## Mathematical check

For `A = [[4, 1], [0, 2]]`, the eigenvalues are 4 and 2. One valid choice is `P = [[1, -0.4472], [0, 0.8944]]` and `D = [[4, 0], [0, 2]]`; NumPy may choose a different nonzero scaling for the eigenvectors, which yields an equivalent diagonalization. The app computes the matching matrices in the same order and verifies `A ≈ P @ D @ P_inverse`.

## Submission reminder

Replace the student-name and ID placeholders, add your own screenshots, and review the explanation in your own words before submitting the final PDF. The app’s exported report is a convenient starting point and sample, not a substitute for the individually required screenshot evidence.
