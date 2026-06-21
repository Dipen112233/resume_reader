from fpdf import FPDF


def safe_text(text):
    if text is None:
        return ""

    text = str(text)

    try:
        text = text.encode("latin-1", "replace").decode("latin-1")
    except:
        pass

    return text


def generate_pdf_report(
    career,
    skills,
    missing_skills,
    roadmap
):

    pdf = FPDF()

    pdf.add_page()

    pdf.set_auto_page_break(
        auto=True,
        margin=15
    )

    pdf.set_font(
        "Arial",
        size=12
    )

    pdf.cell(
        190,
        10,
        txt="SkillBridge AI Career Report",
        new_x="LMARGIN",
        new_y="NEXT"
    )

    pdf.ln(5)

    pdf.cell(
        190,
        10,
        txt=f"Recommended Career: {safe_text(career)}",
        new_x="LMARGIN",
        new_y="NEXT"
    )

    pdf.ln(5)

    pdf.cell(
        190,
        10,
        txt="Detected Skills",
        new_x="LMARGIN",
        new_y="NEXT"
    )

    for skill in skills:
        pdf.cell(
            190,
            8,
            txt=f"- {safe_text(skill)}",
            new_x="LMARGIN",
            new_y="NEXT"
        )

    pdf.ln(5)

    pdf.cell(
        190,
        10,
        txt="Missing Skills",
        new_x="LMARGIN",
        new_y="NEXT"
    )

    for skill in missing_skills:
        pdf.cell(
            190,
            8,
            txt=f"- {safe_text(skill)}",
            new_x="LMARGIN",
            new_y="NEXT"
        )

    pdf.ln(5)

    pdf.cell(
        190,
        10,
        txt="Learning Roadmap",
        new_x="LMARGIN",
        new_y="NEXT"
    )

    for step in roadmap:
        pdf.cell(
            190,
            8,
            txt=f"- {safe_text(step)}",
            new_x="LMARGIN",
            new_y="NEXT"
        )

    file_name = "career_report.pdf"

    pdf.output(file_name)

    return file_name
