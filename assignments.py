import streamlit as st
import pandas as pd
def show_assignments():
    #input values that i have taken
    st.header("Assignment Tracker")
    assignment_name = st.text_input("Assignment Name")
    subject_name = st.text_input("Subject Name")
    due_date = st.date_input("Due Date")
    status = st.selectbox("Status", ["Pending", "Completed"])
    #save button
    if st.button("Save Assignment"):
        if assignment_name.strip() =="":
            st.warning("Please enter assignment name.")
        elif subject_name.strip() =="":
            st.warning("Please enter subject name.")
        else:
            new_assignment = pd.DataFrame({
                "Assignment":[assignment_name],
                "Subject":[subject_name],
                "Due Date":[due_date],
                "Status":[status]
            })
            try:
                old_assignments = pd.read_csv("assignments.csv")
                assignments = pd.concat([old_assignments, new_assignment], ignore_index=True)
            except:
                assignments = new_assignment
            assignments.to_csv("assignments.csv", index=False)
            st.success("Assignment saved successfully.")
    try:
        df = pd.read_csv("assignments.csv")
        #new ui
        pending_count = len(df[df["Status"] == "Pending"])
        completed_count = len(df[df["Status"] == "Completed"])
        st.success(f"✅ completed: {completed_count}")
        st.warning(f"⏳ pending: {pending_count}")
        #new ui
        st.subheader("Saved Assignments")
        st.dataframe(df)
    except:
        st.info("No assignments found.")
    try:
        df =pd.read_csv("assignments.csv")
        st.subheader("Delete Assignment")
        assignment_to_delete = st.selectbox("Select Assignment", df["Assignment"].unique())
        if st.button("Delete Assignment"):
            df =df[df["Assignment"] != assignment_to_delete]
            df.to_csv("assignments.csv", index=False)
            st.success(f"{assignment_to_delete} deleted successfully.")
    except:
        pass
    st.subheader("Update Assignment Status")
    df = pd.read_csv("assignments.csv")
    assignment_to_update = st.selectbox("Select Assignment to Update", df["Assignment"].unique())
    new_status = st.selectbox("New Status", ["Pending", "Completed"])
    if st.button("Update Status"):
        df.loc[df["Assignment"] == assignment_to_update, "Status"] = new_status
        df.to_csv("assignments.csv", index=False)
        st.success(f"Status of {assignment_to_update} updated to {new_status}.")