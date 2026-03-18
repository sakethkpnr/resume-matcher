import streamlit as st
from src.parser import extract_text_from_pdf
from src.preprocess import clean_text
from src.vectorizer import vectorize
from src.similarity import get_similarity
from src.skills import extract_skills, missing_skills

st.title("AI Resume Matcher 🚀")

resume = st.file_uploader("Upload Resume (PDF)")
jd = st.text_area("Paste Job Description")

if st.button("Analyze"):
    if resume and jd:
        # Extract text
        resume_text = extract_text_from_pdf(resume)

        # Clean text
        resume_clean = clean_text(resume_text)
        jd_clean = clean_text(jd)

        # Show cleaned text
        st.subheader("Cleaned Resume Text:")
        st.write(resume_clean[:500])

        # ML Part
        vectors = vectorize([resume_clean, jd_clean])
        score = get_similarity(vectors)

        st.success(f"Match Score: {round(score*100,2)}%")

        # Skill extraction
        resume_skills = extract_skills(resume_clean)
        jd_skills = extract_skills(jd_clean)

        # Missing skills
        missing = missing_skills(resume_skills, jd_skills)

        st.subheader("✅ Matched Skills")
        st.write(resume_skills)

        st.subheader("❌ Missing Skills")
        st.write(missing)

    else:
        st.warning("Upload resume and enter job description")