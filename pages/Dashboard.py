import streamlit as st

st.title("📊 Dashboard")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Resume Score", "85%")

with col2:
    st.metric("Matched Jobs", "12")

with col3:
    st.metric("Skills Missing", "4")

st.divider()

st.subheader("Recent Activity")

st.write("• Resume uploaded")
st.write("• ATS analysis completed")
st.write("• Skill gap report generated")