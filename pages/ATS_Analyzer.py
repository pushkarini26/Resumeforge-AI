import streamlit as st
from sentence_transformers import SentenceTransformer
from sentence_transformers import util

st.title("🎯 ATS Analyzer")

resume_text = st.text_area(
    "Paste Resume Content"
)

job_description = st.text_area(
    "Paste Job Description"
)

if st.button("Analyze ATS Score"):

    model = SentenceTransformer(
        "all-MiniLM-L6-v2"
    )

    resume_embedding = model.encode(
        resume_text,
        convert_to_tensor=True
    )

    jd_embedding = model.encode(
        job_description,
        convert_to_tensor=True
    )

    similarity = util.cos_sim(
        resume_embedding,
        jd_embedding
    )

    ats_score = round(
        float(similarity[0][0]) * 100,
        2
    )

    st.success(
        f"ATS Score: {ats_score}%"
    )

    resume_words = set(
        resume_text.lower().split()
    )

    jd_words = set(
        job_description.lower().split()
    )

    missing_skills = jd_words - resume_words

    st.subheader("Missing Skills")

    if missing_skills:

        for skill in list(missing_skills)[:10]:
            st.write(f"❌ {skill}")

    else:

        st.success(
            "No Missing Skills Found"
        )