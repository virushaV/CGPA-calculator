import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="CGPA Calculator",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Credit Based CGPA Calculator")

st.write("Enter Subject Name, Credits and Grade Points")

num_subjects = st.number_input(
    "Number of Subjects",
    min_value=1,
    max_value=20,
    value=5
)

subjects = []
credits = []
grades = []

for i in range(num_subjects):

    st.subheader(f"Subject {i+1}")

    subject = st.text_input(
        f"Subject Name {i+1}",
        key=f"subject{i}"
    )

    credit = st.number_input(
        f"Credits {i+1}",
        min_value=1,
        max_value=10,
        value=3,
        key=f"credit{i}"
    )

    grade = st.number_input(
        f"Grade Point {i+1}",
        min_value=0.0,
        max_value=10.0,
        step=0.1,
        key=f"grade{i}"
    )

    subjects.append(subject)
    credits.append(credit)
    grades.append(grade)

if st.button("🎯 Calculate CGPA"):

    total_points = sum(c * g for c, g in zip(credits, grades))
    total_credits = sum(credits)

    cgpa = total_points / total_credits

    st.success(f"🎉 Your CGPA is {cgpa:.2f}")

    if cgpa >= 9:
        st.success("🏆 Excellent Performance")
        st.balloons()

    elif cgpa >= 8:
        st.info("🌟 Very Good Performance")

    elif cgpa >= 7:
        st.warning("👍 Good Performance")

    else:
        st.error("📚 Need Improvement")

    df = pd.DataFrame({
        "Subject": subjects,
        "Credits": credits,
        "Grade Point": grades
    })

    st.subheader("📋 Subject Details")
    st.dataframe(df, use_container_width=True)