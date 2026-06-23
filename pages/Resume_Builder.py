import streamlit as st

st.title("📄 Resume Builder")

st.subheader("Choose Resume Template")

selected_template = st.selectbox(
    "Select Template",
    [
        "Modern",
        "ATS Friendly",
        "Minimal"
    ]
)

st.write(f"Selected Template: {selected_template}")

st.subheader("Personal Information")

name = st.text_input("Full Name")

email = st.text_input("Email")

phone = st.text_input("Phone Number")

linkedin = st.text_input("LinkedIn Profile")

github = st.text_input("GitHub Profile")

st.subheader("Education")

college = st.text_input("College Name")

degree = st.text_input("Degree")

cgpa = st.text_input("CGPA")

graduation_year = st.text_input("Graduation Year")

st.subheader("Skills")

skills = st.text_area(
    "Enter skills separated by commas"
)
st.subheader("Projects")

project_name = st.text_input(
    "Project Name"
)

project_description = st.text_area(
    "Project Description"
)

technologies = st.text_input(
    "Technologies Used"
)

if st.button("Generate Resume Preview"):

    st.success("Resume Generated Successfully!")

    st.divider()

    if selected_template == "Modern":

        st.markdown(f"""
# {name}

📧 {email} | 📞 {phone}

🔗 LinkedIn: {linkedin}

💻 GitHub: {github}

---

## 🎓 Education

**{degree}**

{college}

CGPA: {cgpa}

Graduation Year: {graduation_year}

---

## 🛠 Skills

{skills}

---

## 🚀 Projects

### {project_name}

{project_description}

**Technologies:** {technologies}

        """)
