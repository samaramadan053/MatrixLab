"""MatrixLab: an interactive diagonalization studio."""
from __future__ import annotations

import numpy as np
import streamlit as st

from matrixlab.calculations import diagonalize, format_matrix
from matrixlab.reports import build_report

st.set_page_config(page_title="MatrixLab | Diagonalization Studio", page_icon="◈", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&display=swap');
.stApp {background: radial-gradient(ellipse at 75% -15%, #14243d 0%, #0b1020 48%, #080c17 100%); color:#e7edf7;}
[data-testid="stSidebar"] {background:#0b1120;border-right:1px solid #202b40}
h1,h2,h3,p,div {font-family:'Manrope',sans-serif}
.hero {padding:1.2rem 0 1.4rem}.eyebrow {color:#58d6c1;font-size:.78rem;letter-spacing:.18em;font-weight:800;text-transform:uppercase}
.hero h1 {font-size:2.55rem;letter-spacing:-.06em;margin:.35rem 0}.muted{color:#91a0b7}
.card {background:linear-gradient(145deg,rgba(21,32,53,.9),rgba(14,22,39,.92));border:1px solid #26344b;border-radius:16px;padding:1.15rem 1.25rem;margin:.5rem 0}
.metric-label {font-size:.77rem;color:#91a0b7;text-transform:uppercase;letter-spacing:.12em}.metric-value{font-size:1.5rem;font-weight:800;color:#f5f8fc;margin-top:.35rem}
.step {border-left:2px solid #58d6c1;padding:.2rem 0 .2rem 1rem;margin:.8rem 0}.step strong{color:#58d6c1}
code, pre {font-family:'DM Mono',monospace!important}
div[data-testid="stMetric"] {background:#111b2e;padding:1rem;border:1px solid #26344b;border-radius:14px}
button[kind="primary"] {background:#38c8b0;color:#06131a;border:0}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### ◈ MatrixLab")
    st.caption("INTERACTIVE LINEAR ALGEBRA STUDIO")
    mode = st.radio("Workspace", ["Assignment Mode", "Advanced Studio"], label_visibility="collapsed")
    st.divider()
    st.markdown("**TOPIC**\n\nDiagonalization")
    st.markdown("**EXAMPLE**\n\nA = [[4, 1], [0, 2]]")
    st.divider()
    st.caption("Built for learning · Python + NumPy")

st.markdown('<div class="hero"><div class="eyebrow">Linear Algebra · Topic E</div><h1>Diagonalization Studio</h1><div class="muted">Explore eigenstructure, construct P and D, then verify the reconstruction.</div></div>', unsafe_allow_html=True)

if mode == "Assignment Mode":
    st.markdown('<div class="card"><div class="metric-label">Assignment Mode</div><div style="font-size:1.05rem;font-weight:700;margin-top:.35rem">A focused, rubric-aligned solution</div><div class="muted">One 2×2 example · clear outputs · short explanation · report export</div></div>', unsafe_allow_html=True)
    default = np.array([[4., 1.], [0., 2.]])
else:
    st.markdown('<div class="card"><div class="metric-label">Advanced Studio</div><div style="font-size:1.05rem;font-weight:700;margin-top:.35rem">Experiment with any real 2×2 matrix</div><div class="muted">Repeated, complex, and non-diagonalizable cases are diagnosed explicitly.</div></div>', unsafe_allow_html=True)
    default = np.array([[4., 1.], [0., 2.]])

left, right = st.columns([1, 1.35], gap="large")
with left:
    st.subheader("Matrix input")
    a, b = st.columns(2)
    c, d = st.columns(2)
    with a: m11 = st.number_input("a₁₁", value=float(default[0,0]), step=1., key="m11")
    with b: m12 = st.number_input("a₁₂", value=float(default[0,1]), step=1., key="m12")
    with c: m21 = st.number_input("a₂₁", value=float(default[1,0]), step=1., key="m21")
    with d: m22 = st.number_input("a₂₂", value=float(default[1,1]), step=1., key="m22")
    matrix = np.array([[m11,m12],[m21,m22]], dtype=float)
    st.markdown("**A**")
    st.code(format_matrix(matrix), language="text")
    tolerance = st.select_slider("Verification tolerance", options=[1e-4,1e-6,1e-8,1e-10], value=1e-8, format_func=lambda x:f"{x:.0e}")
    st.caption("Real-valued 2×2 matrices are supported in this studio.")

result = diagonalize(matrix, tolerance=tolerance)
with right:
    st.subheader("Live result")
    m1,m2,m3=st.columns(3)
    m1.metric("Diagonalizable", "YES" if result.diagonalizable else "NO")
    m2.metric("Distinct eigenvalues", str(len(result.eigenvalues)))
    m3.metric("Reconstruction error", f"{result.error:.2e}" if result.error is not None else "—")
    if not result.diagonalizable:
        st.warning(result.message)
        st.info("A matrix is diagonalizable when it has enough linearly independent eigenvectors to form P.")
    else:
        st.success(result.message)
        tabs = st.tabs(["Matrices", "Derivation", "Visualization"])
        with tabs[0]:
            cols=st.columns(2)
            for col,(label,value) in zip(cols,[ ("P · Eigenvectors",result.P),("D · Eigenvalues",result.D),("P⁻¹",result.P_inverse),("P D P⁻¹ · Reconstructed A",result.reconstructed) ]):
                with col:
                    st.markdown(f"**{label}**")
                    st.code(format_matrix(value),language="text")
        with tabs[1]:
            st.markdown('<div class="step"><strong>01 · Characteristic equation</strong><br>det(A − λI) = 0</div>',unsafe_allow_html=True)
            st.latex(r"\det\begin{bmatrix}a_{11}-\lambda & a_{12}\\a_{21}&a_{22}-\lambda\end{bmatrix}=0")
            st.markdown("**Eigenvalues**")
            st.write(", ".join(f"λ{i+1} = {v:.6g}" for i,v in enumerate(result.eigenvalues)))
            for i,(value,vector) in enumerate(zip(result.eigenvalues,result.eigenvectors),1):
                st.markdown(f'<div class="step"><strong>0{i+1} · Eigenvector for λ = {value:.6g}</strong><br>Solves (A − λI)v = 0.</div>',unsafe_allow_html=True)
                st.code(format_matrix(vector.reshape(-1,1)),language="text")
            st.latex(r"A=PDP^{-1}\quad\Longleftrightarrow\quad P^{-1}AP=D")
            st.caption(f"Numerical check: max |A − P D P⁻¹| = {result.error:.3e}; tolerance = {tolerance:.0e}.")
        with tabs[2]:
            st.markdown("Eigenvector directions and their image under A")
            st.pyplot(result.figure(), use_container_width=True)

    st.divider()
    st.subheader("Assignment report")
    student_col, id_col = st.columns(2)
    with student_col: student_name=st.text_input("Student full name", placeholder="Enter your full name")
    with id_col: student_id=st.text_input("Student ID", placeholder="Enter your student ID")
    explanation = st.text_area("2–4 sentence explanation", value="Diagonalization writes a matrix as A = P D P⁻¹, where the columns of P are eigenvectors and the diagonal entries of D are the matching eigenvalues. For this matrix, the eigenvalues are 4 and 2, so the two independent eigenvectors form P. The reconstructed matrix P D P⁻¹ matches the original A within numerical tolerance.", height=110)
    if result.diagonalizable:
        pdf=build_report(matrix,result,student_name or "[Enter full name]",student_id or "[Enter student ID]",explanation)
        st.download_button("Download assignment report PDF",pdf,file_name="MatrixLab_Diagonalization_Report.pdf",mime="application/pdf",type="primary")
        st.caption("The report marks screenshot spaces for your genuine code and run screenshots. Capture them after running the project on your computer.")
