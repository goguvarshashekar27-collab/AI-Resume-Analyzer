import plotly.express as px
import streamlit as st
from dotenv import load_dotenv
import traceback

from utils.report_generator import generate_report
from utils.pdf_reader import extract_text_from_pdf
from utils.ats_score import calculate_ats_score
from utils.skills import compare_skills
from utils.ai_suggestions import get_ai_suggestions

# ----------------------------
# Load Environment Variables
# ----------------------------
load_dotenv()

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Analyzer")
st.write("Upload your resume and compare it with a job description using AI.")

# ----------------------------
# Sidebar
# ----------------------------
st.sidebar.title("Navigation")
st.sidebar.write("📄 Upload Resume")
st.sidebar.write("📊 ATS Score")
st.sidebar.write("🛠 Skill Matching")
st.sidebar.write("🤖 AI Suggestions")

# ----------------------------
# Upload Resume
# ----------------------------
uploaded_resume = st.file_uploader(
    "Upload Your Resume (PDF)",
    type=["pdf"]
)

# ----------------------------
# Job Description
# ----------------------------
job_description = st.text_area(
    "Paste Job Description",
    height=250
)

# ----------------------------
# Analyze Button
# ----------------------------
if st.button("Analyze Resume"):

    if uploaded_resume is None:
        st.warning("Please upload a resume first.")

    elif job_description.strip() == "":
        st.warning("Please paste a job description.")

    else:

        st.success("✅ Resume uploaded successfully!")

        # Extract Resume
        resume_text = extract_text_from_pdf(uploaded_resume)

        # ATS Score
        score = calculate_ats_score(
            resume_text,
            job_description
        )

        # Skill Matching
        matched, missing = compare_skills(
            resume_text,
            job_description
        )

        # AI Suggestions
        try:
            suggestions = get_ai_suggestions(
                resume_text,
                job_description
            )

        except Exception as e:
            traceback.print_exc()
            suggestions = f"❌ Gemini Error:\n\n{str(e)}"

        # Generate PDF Report
        report_path = generate_report(
            score,
            matched,
            missing,
            suggestions
        )

        # Download Button
        with open(report_path, "rb") as pdf_file:
            st.download_button(
                label="📥 Download Resume Analysis Report",
                data=pdf_file,
                file_name="AI_Resume_Report.pdf",
                mime="application/pdf"
            )

        # ----------------------------
        # Tabs
        # ----------------------------
        tab1, tab2, tab3, tab4 = st.tabs([
            "📄 Resume",
            "📊 ATS Score",
            "🛠 Skills",
            "🤖 AI Suggestions"
        ])

        # ----------------------------
        # Resume Tab
        # ----------------------------
        with tab1:
            st.subheader("📄 Extracted Resume")
            st.text_area(
                "Resume Content",
                resume_text,
                height=350
            )

        # ----------------------------
        # ATS Score Tab
        # ----------------------------
        with tab2:
            st.subheader("📊 ATS Score")

            st.progress(score / 100)

            st.metric(
                "Resume Match",
                f"{score}%"
            )
            st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("ATS Score", f"{score}%")

with col2:
    st.metric("Matched Skills", len(matched))

with col3:
    st.metric("Missing Skills", len(missing))
    chart_data = {
    "Category": ["Matched Skills", "Missing Skills"],
    "Count": [len(matched), len(missing)]
}

fig = px.pie(
    chart_data,
    names="Category",
    values="Count",
    title="Skill Analysis"
)

st.plotly_chart(fig, use_container_width=True)
if score >= 80:
    st.success("🎉 Excellent Resume! Your resume matches the job description very well.")

elif score >= 60:
    st.warning("👍 Good Resume! You can improve it by adding the missing skills.")

else:
    st.error("⚠️ Resume needs significant improvement for this role.")

        # ----------------------------
        # Skills Tab
        # ----------------------------
        #  with tab3:

col1, col2 = st.columns(2)

with col1:

                st.subheader("✅ Matched Skills")

                if matched:
                    for skill in matched:
                        st.success(skill.title())
                else:
                    st.info("No matched skills found.")

with col2:

                st.subheader("❌ Missing Skills")

                if missing:
                    for skill in missing:
                        st.error(skill.title())
                else:
                    st.success("Excellent! No missing skills found.")

        # ----------------------------
        # AI Suggestions Tab
        # ----------------------------
with tab4:

            st.subheader("🤖 AI Resume Suggestions")

            st.markdown(suggestions)