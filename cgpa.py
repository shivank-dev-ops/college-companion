import streamlit as st
import pandas as pd

def show_cgpa():
    st.header("CGPA Calculator")
    num_semesters = st.number_input("How many semesters have you completed?", min_value=1, max_value=8,value=1, step=1)
    semester_cgpas = []
    for i in range(num_semesters):
        cgpa = st.number_input(f"Semester {i+1} GPA", min_value=0.0, max_value=10.0, value=0.0, step=0.1,key=f"semester_{i}")
        semester_cgpas.append(cgpa)
    if st.button("Calculate CGPA"):
        cgpa = sum(semester_cgpas) / len(semester_cgpas)
        st.success(f"Your CGPA is: {cgpa:.2f}")
        cgpa_df = pd.DataFrame({"CGPA": [round(cgpa, 2)]})
        cgpa_df.to_csv("cgpa.csv", index=False)
