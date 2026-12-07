"""Assignment PDF export with transparent screenshot placeholders."""
from io import BytesIO
import hashlib

import numpy as np
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, PageBreak, Preformatted

# ReportLab releases may pass Python 3.9+'s usedforsecurity keyword even when
# running in an older Python; retain compatibility for the assignment script.
try:
    hashlib.md5(usedforsecurity=False)
except TypeError:  # pragma: no cover - only exercised by old Python/OpenSSL
    import reportlab.pdfbase.pdfdoc as pdfdoc
    pdfdoc.md5 = lambda data=b"", usedforsecurity=False: hashlib.md5(data)

def _python_code(matrix):
    rows = np.array2string(np.asarray(matrix), separator=", ", precision=8, suppress_small=True)
    return f'''import numpy as np

A = np.array({rows}, dtype=float)
eigenvalues, eigenvectors = np.linalg.eig(A)
P = eigenvectors
D = np.diag(eigenvalues)
P_inverse = np.linalg.inv(P)
reconstructed_A = P @ D @ P_inverse

print("A =\\n", A)
print("Eigenvalues =", eigenvalues)
print("Eigenvectors (columns of P) =\\n", P)
print("P =\\n", P)
print("D =\\n", D)
print("P inverse =\\n", P_inverse)
print("P @ D @ P inverse =\\n", reconstructed_A)
print("Verification successful:", np.allclose(A, reconstructed_A))'''


def build_report(matrix, result, student_name: str, student_id: str, explanation: str) -> bytes:
    stream = BytesIO()
    doc = SimpleDocTemplate(stream, pagesize=A4, rightMargin=20*mm, leftMargin=20*mm, topMargin=17*mm, bottomMargin=18*mm, title="MatrixLab Diagonalization Assignment")
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="Brand", parent=styles["Title"], textColor=colors.HexColor("#17304f"), fontSize=23, leading=28, alignment=TA_CENTER, spaceAfter=5))
    styles.add(ParagraphStyle(name="Sub", parent=styles["Normal"], textColor=colors.HexColor("#408d87"), alignment=TA_CENTER, fontSize=9, spaceAfter=15))
    styles.add(ParagraphStyle(name="Section", parent=styles["Heading2"], textColor=colors.HexColor("#17304f"), fontSize=13, leading=17, spaceBefore=9, spaceAfter=5))
    styles.add(ParagraphStyle(name="Body2", parent=styles["BodyText"], fontSize=9.5, leading=14, spaceAfter=5))
    styles.add(ParagraphStyle(name="Code2", fontName="Courier", fontSize=7.1, leading=9.2, leftIndent=6, rightIndent=6, backColor=colors.HexColor("#f1f4f8"), borderPadding=7, spaceAfter=5))
    story = [Paragraph("MATRIXLAB", styles["Brand"]), Paragraph("LINEAR ALGEBRA · INDIVIDUAL PYTHON ASSIGNMENT", styles["Sub"]), Paragraph("1. Student Information", styles["Section"])]
    info = Table([["Full name", student_name], ["Student ID", student_id], ["Faculty", "Faculty of Artificial Intelligence"], ["University", "Delta University for Science and Technology"]], colWidths=[38*mm, 132*mm])
    info.setStyle(TableStyle([("BACKGROUND",(0,0),(0,-1),colors.HexColor("#eaf0f6")),("GRID",(0,0),(-1,-1),.4,colors.HexColor("#ccd5df")),("FONTNAME",(0,0),(-1,-1),"Helvetica"),("FONTSIZE",(0,0),(-1,-1),9),("VALIGN",(0,0),(-1,-1),"MIDDLE"),("LEFTPADDING",(0,0),(-1,-1),8),("TOPPADDING",(0,0),(-1,-1),7),("BOTTOMPADDING",(0,0),(-1,-1),7)]))
    matrix_text = np.array2string(np.asarray(matrix), separator=", ", precision=6, suppress_small=True)
    story += [info, Paragraph("2. Selected Topic", styles["Section"]), Paragraph("Topic E – Diagonalization", styles["Body2"]), Paragraph("3. Mathematical Example", styles["Section"]), Paragraph(f"Given A = {matrix_text}, find its eigenvalues and eigenvectors. Form P from the eigenvectors as columns and D from their corresponding eigenvalues, then verify A = P D P^-1.", styles["Body2"]), Preformatted("A = " + matrix_text, styles["Code2"]), Paragraph("Eigenvalues: " + ", ".join(f"{v:.6g}" for v in result.eigenvalues), styles["Body2"]), PageBreak(), Paragraph("4. Python Code Screenshot", styles["Section"]), Paragraph("The following is the complete, runnable code used for this example. The screenshot box below is intentionally left for a genuine screenshot captured from your own run.", styles["Body2"]), Preformatted(_python_code(matrix), styles["Code2"])]
    box = Table([[Paragraph("INSERT YOUR GENUINE CODE SCREENSHOT HERE<br/><font size='8'>Capture your editor with the complete code visible.</font>", styles["Body2"])]], colWidths=[170*mm], rowHeights=[31*mm])
    box.setStyle(TableStyle([("BOX",(0,0),(-1,-1),1,colors.HexColor("#90a0b5")),("BACKGROUND",(0,0),(-1,-1),colors.HexColor("#f7f9fb")),("ALIGN",(0,0),(-1,-1),"CENTER"),("VALIGN",(0,0),(-1,-1),"MIDDLE")]))
    story += [box, Paragraph("5. Run/Output Screenshots", styles["Section"]), Paragraph("Console output from the selected example:", styles["Body2"]), Preformatted(_sample_output(matrix, result), styles["Code2"])]
    box2 = Table([[Paragraph("INSERT YOUR GENUINE RUN / OUTPUT SCREENSHOT HERE<br/><font size='8'>Run the program locally and capture the actual terminal or app output.</font>", styles["Body2"])]], colWidths=[170*mm], rowHeights=[29*mm])
    box2.setStyle(TableStyle([("BOX",(0,0),(-1,-1),1,colors.HexColor("#90a0b5")),("BACKGROUND",(0,0),(-1,-1),colors.HexColor("#f7f9fb")),("ALIGN",(0,0),(-1,-1),"CENTER"),("VALIGN",(0,0),(-1,-1),"MIDDLE")]))
    box3 = Table([[Paragraph("INSERT YOUR GENUINE FINAL RESULT SCREENSHOT HERE<br/><font size='8'>Show the final verification result clearly.</font>", styles["Body2"])]], colWidths=[170*mm], rowHeights=[22*mm])
    box3.setStyle(TableStyle([("BOX",(0,0),(-1,-1),1,colors.HexColor("#90a0b5")),("BACKGROUND",(0,0),(-1,-1),colors.HexColor("#f7f9fb")),("ALIGN",(0,0),(-1,-1),"CENTER"),("VALIGN",(0,0),(-1,-1),"MIDDLE")]))
    story += [box2, Paragraph("Screenshot 3 · Final result", styles["Body2"]), box3, PageBreak(), Paragraph("6. Short Explanation", styles["Section"]), Paragraph(explanation.replace("&","&amp;"), styles["Body2"]), Paragraph("Before submission: replace all three screenshot boxes with clear screenshots from your own run and confirm your student information.", ParagraphStyle(name="Note", parent=styles["Body2"], textColor=colors.HexColor("#9b4c1b"), fontSize=8))]
    doc.build(story)
    return stream.getvalue()


def _sample_output(matrix, result):
    return (f"A =\n{np.array2string(matrix, precision=2)}\nEigenvalues = {np.array2string(result.eigenvalues, precision=4)}\nP =\n{np.array2string(result.P, precision=4)}\nD =\n{np.array2string(result.D, precision=4)}\nP inverse =\n{np.array2string(result.P_inverse, precision=4)}\nP @ D @ P inverse =\n{np.array2string(result.reconstructed, precision=4)}\nVerification successful: {result.diagonalizable}")
