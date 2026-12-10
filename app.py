
import streamlit as st
import PyPDF2
import re

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄"
)

st.title("📄 AI Resume Analyzer")
st.write("Upload your resume and analyze your skills.")

uploaded_file = st.file_uploader(
    "Upload your Resume (PDF)",
    type=["pdf"]
)

if uploaded_file is not None:
    reader = PyPDF2.PdfReader(uploaded_file)

    resume_text = ""

    for page in reader.pages:
        resume_text += page.extract_text() or ""

    st.subheader("Extracted Resume Text")
    st.text_area("Resume Content", resume_text, height=250)

    skills = [
        "Python", "Java", "SQL",
        "HTML", "CSS", "Excel",
        "Machine Learning", "Git"
    ]

    found_skills = [
        skill for skill in skills
        if re.search(
            r"\b" + re.escape(skill) + r"\b",
            resume_text,
            re.IGNORECASE
        )
    ]

    st.subheader("Your Skills")
    st.write(found_skills)

    st.success("Resume Analysis Completed!")

