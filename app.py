
import streamlit as st
import pandas as pd
import joblib

# 1. Load the saved model
model = joblib.load('student_placement_model.pkl')

# 2. App title
st.title("🎓 Student Placement Predictor")
st.write("Enter the student details below to predict placement.")

# 3. User inputs
cgpa = st.slider("CGPA", 5.0, 10.0, 7.5, 0.1)
attendance = st.slider("Attendance (%)", 45.0, 100.0, 80.0, 1.0)
internships = st.selectbox("Number of Internships", [0, 1, 2, 3])
coding_score = st.slider("Coding Score", 0.0, 100.0, 70.0, 1.0)
backlogs = st.selectbox("Active Backlogs", [0, 1, 2, 3])
comm_skill = st.selectbox("Communication Skill", ["High", "Medium", "Low"])

# 4. Convert inputs to match training features
comm_map = {"High": 0, "Low": 1, "Medium": 2}
comm_code = comm_map[comm_skill]

overall_score = (cgpa * 10) + coding_score

if cgpa > 8.0:
    cgpa_code = 0  # High
elif cgpa <= 6.5:
    cgpa_code = 1  # Low
else:
    cgpa_code = 2  # Medium

# 5. Predict button
if st.button("Predict Placement"):

    student_data = pd.DataFrame(
        [[cgpa, attendance, internships, coding_score,
          backlogs, comm_code, overall_score, cgpa_code]],
        columns=[
            'CGPA', 'Attendance_Pct', 'Internships',
            'Coding_Score', 'Backlogs', 'Comm_Code',
            'Overall_Score', 'CGPA_Code'
        ]
    )

    # Rename columns
    student_data = student_data.rename(columns={
        'Comm_Code': 'Comm code',
        'Overall_Score': 'overall score'
    })

    # 6. Predict placement
    prediction = model.predict(student_data)[0]

    if prediction == 1:
        st.success("✅ Result: Likely to be PLACED!")
    else:
        st.error(
            "❌ Result: Likely NOT Placed. "
            "Focus on coding, internships, or clearing backlogs."
        )
