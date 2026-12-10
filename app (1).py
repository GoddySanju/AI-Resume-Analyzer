import streamlit as st
import PyPDF2
import re
import pandas as pd

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Analyzer")
st.write("Upload your resume and discover your skills, job matches and learning roadmap.")

# Job database
jobs = {
    "Python Developer": ["Python", "SQL", "Git"],
    "Data Analyst": ["Python", "SQL", "Excel"],
    "Web Developer": ["HTML", "CSS", "JavaScript"],
    "Java Developer": ["Java", "SQL", "Git"],
    "ML Engineer": ["Python", "Machine Learning", "SQL"]
}

# Learning roadmap
roadmap = {
    "Python": "Learn Python basics, functions and OOP.",
    "Java": "Learn Java fundamentals, OOP and collections.",
    "SQL": "Practice SQL queries, joins and databases.",
    "HTML": "Learn HTML tags, forms and page structure.",
    "CSS": "Practice CSS layouts, flexbox and responsive design.",
    "JavaScript": "Learn JavaScript basics and DOM manipulation.",
    "Excel": "Learn formulas, charts and pivot tables.",
    "Git": "Practice Git commands and GitHub repositories.",
    "Machine Learning": "Study ML algorithms and build small projects."
}

uploaded_file = st.file_uploader(
    "Upload your resume (PDF)",
    type=["pdf"]
)

if uploaded_file is not None:
    try:
        reader = PyPDF2.PdfReader(uploaded_file)
        resume_text = ""

        for page in reader.pages:
            resume_text += page.extract_text() or ""

        if not resume_text.strip():
            st.error("Could not extract text. Please upload a text-based PDF.")
        else:
            st.success("Resume analysis completed!")

            st.subheader("📃 Extracted Resume Text")
            st.text_area("Resume Content", resume_text, height=200)

            # Skill extraction
            skill_list = [
                "Python", "Java", "SQL", "HTML", "CSS",
                "JavaScript", "Excel", "Machine Learning", "Git"
            ]

            resume_lower = resume_text.lower()

            found_skills = [
                skill for skill in skill_list
                if re.search(
                    r"(?<![a-z0-9])" + re.escape(skill.lower()) + r"(?![a-z0-9])",
                    resume_lower
                )
            ]

            st.subheader("💡 Your Skills")

            if found_skills:
                st.write(", ".join(found_skills))
            else:
                st.warning("No listed skills found.")

            # Job recommendations
            st.subheader("💼 Job Recommendations")

            results = []

            for job, required_skills in jobs.items():
                matched = [
                    skill for skill in required_skills
                    if skill in found_skills
                ]

                missing = [
                    skill for skill in required_skills
                    if skill not in found_skills
                ]

                score = round(
                    len(matched) / len(required_skills) * 100
                )

                results.append({
                    "Job Role": job,
                    "Match Score (%)": score,
                    "Matched Skills": ", ".join(matched) or "None",
                    "Missing Skills": ", ".join(missing) or "None"
                })

            results.sort(
                key=lambda x: x["Match Score (%)"],
                reverse=True
            )

            df = pd.DataFrame(results)

            st.dataframe(df, use_container_width=True)

            # Best match
            best = results[0]

            st.subheader("🏆 Best Job Match")
            st.metric(
                best["Job Role"],
                f'{best["Match Score (%)"]}% Match'
            )

            # Missing skills and roadmap
            st.subheader("📚 Skill Gap Analysis & Learning Roadmap")

            for result in results:
                with st.expander(result["Job Role"]):
                    missing_skills = result["Missing Skills"]

                    if missing_skills == "None":
                        st.success("You have all the required skills!")
                    else:
                        for skill in missing_skills.split(", "):
                            st.write(f"**{skill}:** {roadmap[skill]}")

            # Download report
            st.subheader("📥 Download Analysis Report")

            csv = df.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="Download Job Analysis CSV",
                data=csv,
                file_name="resume_analysis_report.csv",
                mime="text/csv"
            )

    except Exception as e:
        st.error(f"Error analyzing resume: {e}")

