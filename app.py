import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from utils.parser import extract_text
from utils.preprocess import clean_text
from utils.ats import (
    calculate_detailed_score,
    find_skills,
    find_technical_skills,
    find_soft_skills,
    get_top_keywords,
    predict_category,
    extract_resume_info,
    generate_recommendations
)

st.set_page_config(
    page_title="Resume ATS Scorer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Resume ATS Scorer")

# Sidebar for navigation
page = st.sidebar.radio("Choose Analysis", ["Quick Score", "Detailed Analysis", "Resume Extraction"])

col1, col2 = st.columns([1, 1])

with col1:
    uploaded_file = st.file_uploader(
        "Upload Resume PDF",
        type=["pdf"]
    )

with col2:
    jd = st.text_area(
        "Paste Job Description",
        height=150
    )

if st.button("Analyze Resume", type="primary"):

    if uploaded_file is None:
        st.warning("Please upload a resume.")
        st.stop()

    if jd.strip() == "":
        st.warning("Please paste a Job Description.")
        st.stop()

    try:
        resume_text = extract_text(uploaded_file)

        if not resume_text:
            st.error("Unable to extract text from PDF.")
            st.stop()

        resume_clean = clean_text(resume_text)
        jd_clean = clean_text(jd)

        if page == "Quick Score":
            # Original functionality - Quick Score
            matched, missing = find_skills(resume_clean, jd_clean)
            
            total_skills = len(matched) + len(missing)

            if total_skills > 0:
                score = round((len(matched) / total_skills) * 100, 2)
            else:
                score = 0.0

            st.markdown("---")
           
            res_col1, res_col2 = st.columns(2)
            with res_col1:
                st.metric(label="📊 Final ATS Score", value=f"{score}%")
            with res_col2:
                category = predict_category(resume_clean)
                st.metric(label="🎯 Predicted Category", value=category)

            st.markdown("---")

            skill_col1, skill_col2 = st.columns(2)

            with skill_col1:
                st.subheader("✅ Matched Skills")
                if len(matched) > 0:
                    for skill in list(matched):
                        st.success(f"✔ {skill}")
                else:
                    st.info("No matched skills found.")

            with skill_col2:
                st.subheader("❌ Missing Skills")
                if len(missing) > 0:
                    for skill in list(missing):
                        st.error(f"✘ {skill}")
                else:
                    st.info("No missing skills found. Great job!")

            if total_skills > 0:
                st.markdown("---")
                st.subheader("📊 Skill Match Analysis Chart")

                data = pd.DataFrame({
                    "Category": ["Matched", "Missing"],
                    "Count": [len(matched), len(missing)]
                })
                
                fig, ax = plt.subplots()
                ax.pie(data["Count"], labels=data["Category"], autopct="%1.1f%%", colors=["#90EE90", "#FFB6C6"])
                st.pyplot(fig)

        elif page == "Detailed Analysis":
            # NEW: Detailed Analysis with Technical and Soft Skills
            st.markdown("---")
            
            # Detailed Scores
            score_info = calculate_detailed_score(resume_clean, jd_clean)
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric(
                    label="📊 Overall Score",
                    value=f"{score_info['overall_score']}%",
                    delta=f"{score_info['overall_score']}% match"
                )
            
            with col2:
                st.metric(
                    label="💻 Technical Score",
                    value=f"{score_info['technical_score']}%"
                )
            
            with col3:
                st.metric(
                    label="🤝 Soft Skills Score",
                    value=f"{score_info['soft_skills_score']}%"
                )
            
            st.markdown("---")
            
            # Technical Skills Section
            st.subheader("💻 Technical Skills")
            tech_col1, tech_col2 = st.columns(2)
            
            with tech_col1:
                st.write("**✅ Matched Technical Skills**")
                if score_info['matched_technical']:
                    for skill in score_info['matched_technical']:
                        st.success(f"✔ {skill}")
                else:
                    st.info("No matched technical skills")
            
            with tech_col2:
                st.write("**❌ Missing Technical Skills**")
                if score_info['missing_technical']:
                    for skill in score_info['missing_technical']:
                        st.error(f"✘ {skill}")
                else:
                    st.success("All technical skills matched! 🎉")
            
            st.markdown("---")
            
            # Soft Skills Section
            st.subheader("🤝 Soft Skills")
            soft_col1, soft_col2 = st.columns(2)
            
            with soft_col1:
                st.write("**✅ Matched Soft Skills**")
                if score_info['matched_soft_skills']:
                    for skill in score_info['matched_soft_skills']:
                        st.success(f"✔ {skill}")
                else:
                    st.info("No matched soft skills")
            
            with soft_col2:
                st.write("**❌ Missing Soft Skills**")
                if score_info['missing_soft_skills']:
                    for skill in score_info['missing_soft_skills']:
                        st.error(f"✘ {skill}")
                else:
                    st.success("All soft skills matched! 🎉")
            
            st.markdown("---")
            
            # Skills Comparison Chart
            st.subheader("📊 Skills Comparison")
            
            chart_data = pd.DataFrame({
                "Category": ["Technical Matched", "Technical Missing", "Soft Skills Matched", "Soft Skills Missing"],
                "Count": [
                    len(score_info['matched_technical']),
                    len(score_info['missing_technical']),
                    len(score_info['matched_soft_skills']),
                    len(score_info['missing_soft_skills'])
                ]
            })
            
            fig, ax = plt.subplots(figsize=(10, 5))
            x_pos = range(len(chart_data))
            colors = ['#90EE90', '#FFB6C6', '#87CEEB', '#FFD700']
            ax.bar(x_pos, chart_data["Count"], color=colors)
            ax.set_xticks(x_pos)
            ax.set_xticklabels(chart_data["Category"], rotation=15, ha='right')
            ax.set_ylabel("Count")
            ax.set_title("Skills Match Distribution")
            st.pyplot(fig)

        elif page == "Resume Extraction":
            # NEW: Resume Information Extraction
            st.markdown("---")
            
            resume_info = extract_resume_info(resume_text)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("📋 Personal Information")
                st.write(f"**Name:** {resume_info['name']}")
                st.write(f"**Email:** {resume_info['email'] or 'Not found'}")
                st.write(f"**Phone:** {resume_info['phone'] or 'Not found'}")
            
            with col2:
                st.subheader("🎓 Professional Details")
                st.write(f"**Years of Experience:** {resume_info['years_of_experience']} years")
                if resume_info['education']:
                    st.write(f"**Education:** {', '.join(resume_info['education'])}")
                else:
                    st.write("**Education:** Not found")
                
                if resume_info['certifications']:
                    st.write(f"**Certifications:** {', '.join(resume_info['certifications'])}")
                else:
                    st.write("**Certifications:** None found")
            
            st.markdown("---")
            
            # Generate recommendations
            score_info = calculate_detailed_score(resume_clean, jd_clean)
            recommendations = generate_recommendations(resume_info, score_info, jd_clean)
            
            st.subheader("💡 Recommendations for Improvement")
            
            if recommendations:
                for rec in recommendations:
                    if rec['type'] == 'critical':
                        st.error(f"🔴 {rec['message']}")
                    elif rec['type'] == 'improvement':
                        st.warning(f"🟡 {rec['message']}")
                    elif rec['type'] == 'contact':
                        st.warning(f"📞 {rec['message']}")
                    elif rec['type'] == 'education':
                        st.info(f"🎓 {rec['message']}")
                    elif rec['type'] == 'certification':
                        st.info(f"🏆 {rec['message']}")
                    elif rec['type'] == 'experience':
                        st.info(f"💼 {rec['message']}")
            else:
                st.success("✅ Resume looks great! No major recommendations.")
            
            st.markdown("---")

    except Exception as e:
        msg = str(e)
        low = msg.lower()
        if "poppler" in low or "unable to get page count" in low or "pdf2image" in low:
            st.error(
                "An error occurred while processing the PDF: poppler (required by pdf2image) may not be installed or accessible. "
                "Install poppler and add its `bin` folder to your PATH, or set the POPPLER_PATH environment variable."
            )
            with st.expander("Troubleshooting details"):
                st.write(msg)
        else:
            st.error(f"An error occurred: {msg}")