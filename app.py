
import streamlit as st
import plotly.express as px

from resume_parser import extract_resume_text
from job_matcher import calculate_match


# PAGE CONFIGURATION
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# APPLICATION HEADER
st.title("📄 AI Resume Analyzer & Job Matcher")

st.caption(
    "Analyze resumes, identify skills and compare job descriptions."
)

st.divider()


# SIDEBAR
st.sidebar.title("Navigation")

st.sidebar.info(
    "Upload your resume and compare it with a job description."
)


# RESUME UPLOAD
st.header("1. Upload Your Resume")

uploaded_file = st.file_uploader(
    "Choose your resume (PDF)",
    type=["pdf"]
)


# JOB DESCRIPTION
st.header("2. Enter Job Description")

job_description = st.text_area(
    "Paste the job description here",
    height=250,
    placeholder="Paste the complete job description..."
)


# ANALYZE BUTTON
if st.button("Analyze Resume", type="primary"):

    if uploaded_file is None:

        st.error("Please upload your resume.")

    elif not job_description.strip():

        st.error("Please enter a job description.")

    else:

        with st.spinner("Analyzing your resume..."):

            resume_text = extract_resume_text(uploaded_file)

            if resume_text.startswith("Error reading resume:"):

                st.error(resume_text)

            elif resume_text.startswith("No readable text"):

                st.error(resume_text)

            else:

                results = calculate_match(
                    resume_text,
                    job_description
                )

                st.session_state["results"] = results


# DISPLAY RESULTS
if "results" in st.session_state:

    results = st.session_state["results"]

    st.divider()

    st.header("3. Analysis Results")

    col1, col2 = st.columns(2)

    col1.metric(
        "Resume Match Score",
        f"{results['match_percentage']}%"
    )

    col2.metric(
        "Matching Skills",
        len(results["matching_skills"])
    )

    st.subheader("Matching Skills")

    if results["matching_skills"]:

        st.success(
            ", ".join(results["matching_skills"])
        )

    else:

        st.info("No matching skills found.")

    st.subheader("Missing Skills")

    if results["missing_skills"]:

        st.warning(
            ", ".join(results["missing_skills"])
        )

    else:

        st.success("No missing skills identified.")

    st.subheader("Skills Analysis")

    skills_data = {
        "Category": ["Matching Skills", "Missing Skills"],
        "Count": [
            len(results["matching_skills"]),
            len(results["missing_skills"])
        ]
    }

    fig = px.pie(
        skills_data,
        names="Category",
        values="Count",
        title="Job Skill Comparison",
        hole=0.4
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Resume Skills")

    st.write(
        ", ".join(results["resume_skills"])
        if results["resume_skills"]
        else "No listed skills detected."
    )

    st.caption(
        "The match score measures text similarity, "
        "not a hiring probability."
    )


# FOOTER
st.divider()

st.caption(
    "Built with Python, Streamlit, PyPDF, Scikit-learn and Plotly"
)
