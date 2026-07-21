import streamlit as st
st.set_page_config(page_title="College Companion",page_icon="🎓", layout="wide")
import plotly.express as px
import pandas as pd
from attendance import show_attendance
from assignments import show_assignments
from notes import show_notes
from cgpa import show_cgpa
# st.title("  college companion")
st.sidebar.title("College Companion")
st.sidebar.markdown("---")
page = st.sidebar.selectbox(
    "Choose a module",
    [
        "Dashboard",
        "Attendance",
        "Assignments",
        "CGPA Calculator",
        "Notes",
    ]
)
st.sidebar.markdown("---")
# st.write(f"You selected: {page}")
if page == "Dashboard":
    st.title("🎓 College Companion")
    st.caption("Your all-in-one solution for managing college life.")
    st.markdown("---")
    # error handling for reading assignments.csv file
    try:
        assignments_df = pd.read_csv("assignments.csv")
        total_assignments = len(assignments_df)
        pending_assignments = len(assignments_df[assignments_df["Status"] == "Pending"])
        completed_assignments = len(assignments_df[assignments_df["Status"] == "Completed"])
    except:
        total_assignments = 0
        pending_assignments = 0
        completed_assignments = 0
    # error handling for reading cgpa.csv file
    try:
        cgpa_df = pd.read_csv("cgpa.csv")
        current_cgpa = cgpa_df["CGPA"].iloc[-1]
    except:
        current_cgpa = "N/A"
    st.subheader("📊 Academic Overview")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Assignments", total_assignments)
    with col2:
        st.metric("Pending Assignments", pending_assignments)
    with col3:
        st.metric("Completed Assignments", completed_assignments)
    st.subheader("📈 Performance Metrics")
    col4, col5, col6 = st.columns(3)
    with col4:
        st.metric("Current CGPA", current_cgpa)
    #error handling for reading attendace_records.csv file
    try:
        attendance_df = pd.read_csv("attendance_records.csv")
        average_attendance = round(attendance_df["Percentage"].mean(), 2)
    except:
        average_attendance = "N/A"
    with col5:
        st.metric("Attendance", average_attendance)
    #error handling for reading notes.csv file
    try:
        notes_df = pd.read_csv("notes.csv")
        total_notes = len(notes_df)
    except:
        total_notes = 0
    with col6:
        st.metric("Total Notes", total_notes)
    st.markdown("---")
    #for making chart interactive
    selected_subject = st.selectbox("Select subject", attendance_df["Subject"].unique())
    filtered_df = attendance_df[attendance_df["Subject"] == selected_subject]
    #for plotting attendance percentage
    try:
        attendance_df = pd.read_csv("attendance_records.csv")
        st.subheader("📊 Attendance Overview")
        fig = px.bar(filtered_df, x="Subject", y="Percentage", color="Subject", title=f"Attendance for {selected_subject}")
        st.plotly_chart(fig, use_container_width=True)
    except:
        st.info("No attendance records found to display.")
    #for plotting assignment status
    try:
        assignments_df = pd.read_csv("assignments.csv")
        status_counts = assignments_df["Status"].value_counts()
        st.subheader("📊 Assignment Status Overview")
        fig = px.pie(values=status_counts.values, names=status_counts.index, title="Pending vs Completed Assignments")
        st.plotly_chart(fig, use_container_width=True)
    except:
        st.info("No assignment records found to display.")

elif page == "Attendance":
    show_attendance()

elif page == "Assignments":
    show_assignments()

elif page == "CGPA Calculator":
    show_cgpa()
    
elif page == "Notes":
    show_notes()