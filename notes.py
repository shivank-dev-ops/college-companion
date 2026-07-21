import streamlit as st 
import pandas as pd 

def show_notes():
    st.header("Notes Module")
    note_title = st.text_input("Note Title")
    note_content = st.text_area("Note Content")
    #code for saving notes to a CSV file
    if st.button("Save Note"):
            if note_title.strip() == "":
                st.warning("Please enter a title for the note.")
            elif note_content.strip() == "":
                st.warning("Please enter content for the note.")
            else:
                new_note = pd.DataFrame({
                "Title": [note_title],
                "Content": [note_content]
                })
                try:
                    old_notes = pd.read_csv("notes.csv")
                    notes = pd.concat([old_notes, new_note], ignore_index=True)
                except:
                    notes = new_note
                notes.to_csv("notes.csv", index=False)
                st.success("Note saved successfully.")
    
    try:
        df = pd.read_csv("notes.csv")
        st.subheader("Saved Notes")
        with st.expander("📋 View Saved Notes"):
            st.dataframe(df)
    except:
        st.info("No notes found.")
    # delete section
    if df.empty:
        st.info("No notes available to delete.")
    else:
        st.subheader("🗑️ Delete Note")
        try:
            df = pd.read_csv("notes.csv")
            note_to_delete = st.selectbox("Select Note", df["Title"].unique())
            if st.button("Delete Note"):
                df = df[df["Title"] != note_to_delete]
                df.to_csv("notes.csv", index=False)
                st.success(f"{note_to_delete} deleted successfully.")
        except Exception as e:
            st.write(type(e))
            st.write(e)
        st.subheader("✏️ Update Note")

    try:
        df = pd.read_csv("notes.csv")

        if df.empty:
            st.info("No notes available to update.")

        else:
            note_to_update = st.selectbox(
                "Select Note to Update",
                df["Title"].unique()
            )

            selected_note = df[df["Title"] == note_to_update].iloc[0]

            updated_content = st.text_area(
                "Edit Content",
                value=selected_note["Content"]
            )

            if st.button("Update Note"):
                df.loc[
                    df["Title"] == note_to_update,
                    "Content"
                ] = updated_content

                df.to_csv("notes.csv", index=False)

                st.success("Note updated successfully!")

    except:
        st.info("No notes available.")