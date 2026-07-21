import streamlit as st
import pandas as pd
from utils import load_csv, save_csv
def show_attendance():
    st.header("Attendance Tracker")
    subject = st.text_input("Subject Name")
    attended = st.number_input("Classes Attended", min_value=0,step=1)
    total = st.number_input("Total Classes", min_value=1,step=1)
    percentage = (attended / total) * 100
    if st.button("Calculate Attendance"):
        if attended > total:
             st.error("Total classes must be greater than or equal to attended classes.")
        else:
            
            st.success(f"Attendance Percentage for {subject}: {percentage:.2f}%")
    if st.button("Save Attendance"):
        if subject.strip() == "":
            st.warning("Please enter subject name.")
        elif attended > total:
            st.warning("Total classes must be greater than or equal to attended classes.")
        else:
            new_record = pd.DataFrame({
                "Subject": [subject],
                "Attended": [int(attended)],
                "Total": [int(total)],
                "Percentage": [round(percentage,2)]
            })

            old_data = load_csv("attendance_records.csv")

            if not old_data.empty:
                data = pd.concat([old_data, new_record], ignore_index=True)
            else:
                data = new_record
            save_csv(data, "attendance_records.csv")
            st.success("Attendance saved successfully.")
    df = load_csv("attendance_records.csv")

    if not df.empty:
        st.subheader("Saved Attendance")
        st.dataframe(df)
    else:
        st.info("No attendance records found.")