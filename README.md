# 🎓 College Companion
[![Live App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://college-companion.streamlit.app)
A student productivity application built with **Python**, **Streamlit**, **Pandas**, and **Plotly** to help students manage their academic life efficiently.

---

## 🚀 Features

### 📊 Dashboard
- View attendance statistics
- View assignment statistics
- View current CGPA
- Interactive charts using Plotly

### 📚 Attendance Tracker
- Add attendance records
- Calculate attendance percentage
- View saved attendance
- Input validation

### 📝 Assignment Tracker
- Add assignments
- Update assignment status
- Delete assignments
- Track pending and completed assignments

### 📒 Notes Manager
- Create notes
- View notes
- Update notes
- Delete notes

### 🎓 CGPA Calculator
- Dynamic semester selection (1–8 semesters)
- Automatic CGPA calculation
- Save latest CGPA

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Pandas
- Plotly

---

## 📁 Project Structure

```text
college-companion/
│
├── app.py
├── attendance.py
├── assignments.py
├── notes.py
├── cgpa.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── attendance.csv
├── assignments.csv
├── notes.csv
├── cgpa.csv
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/college-companion.git
```

### Move into the project

```bash
cd college-companion
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate the virtual environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
streamlit run app.py
```

---

## 📈 Future Improvements

- User Authentication
- SQLite/MySQL Database
- Reminder Notifications
- Search Notes
- Export Reports to PDF
- Dark/Light Theme Toggle

---
