import streamlit as st

from resume_parser import extract_resume_text

from career_engine import (
    extract_skills,
    recommend_career,
    find_skill_gap
)

from roadmap_generator import generate_roadmap

from report_generator import generate_pdf_report


st.set_page_config(
    page_title="AI_CAREER_ASSISTANT",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 SkillBridge AI")

st.subheader(
    "AI-Powered Career Guidance Platform"
)

uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

if uploaded_file:

    st.success(
        "Resume Uploaded Successfully"
    )

    resume_text = extract_resume_text(
        uploaded_file
    )

    st.subheader("Resume Content")

    st.text_area(
        "Extracted Text",
        resume_text,
        height=250
    )

    skills = extract_skills(
        resume_text
    )

    st.subheader(
        "Detected Skills"
    )

    if skills:
        st.write(skills)
    else:
        st.warning(
            "No skills detected"
        )

    career = recommend_career(
        skills
    )

    st.metric(
        label="Best Career Match",
        value=career
    )

    missing_skills = find_skill_gap(
        skills,
        career
    )

    st.subheader(
        "Skill Gap Analysis"
    )

    if missing_skills:

        for skill in missing_skills:
            st.write(
                f"❌ {skill}"
            )

    else:
        st.success(
            "No Skill Gaps Found"
        )

    roadmap = generate_roadmap(
        missing_skills
    )

    st.subheader(
        "Personalized Learning Roadmap"
    )

    for step in roadmap:
        st.write(
            f"🚀 {step}"
        )

    report_file = generate_pdf_report(
        career,
        skills,
        missing_skills,
        roadmap
    )

    with open(
        report_file,
        "rb"
    ) as pdf_file:

        st.download_button(
            label="📄 Download Career Report",
            data=pdf_file,
            file_name="SkillBridge_Report.pdf",
            mime="application/pdf"
        )