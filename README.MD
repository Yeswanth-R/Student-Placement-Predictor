# 🎓 Student Placement Predictor

### Turning Student Data into Placement Insights with Machine Learning

## 🚀 Project Overview

The **Student Placement Predictor** is a Machine Learning project designed to predict a student's placement outcome based on academic performance, technical skills, and other relevant factors.

The project combines model training in Google Colab with a user-friendly Streamlit application, allowing users to enter student details and receive a prediction.

## ✨ Key Features

- Predicts student placement status using a trained ML model.
- Interactive web interface built with Streamlit.
- Accepts multiple student-related inputs.
- Uses a saved model to generate predictions.
- Connects model training and application development into one workflow.

## 📊 Prediction Inputs

The application considers the following information:

| Input | Description |
|---|---|
| CGPA | Academic performance |
| Attendance | Attendance percentage |
| Internships | Number of internships |
| Coding Score | Coding assessment score |
| Backlogs | Number of active backlogs |
| Communication Skill | High, Medium, or Low |

## 🛠️ Technologies Used

- **Python** – Main programming language
- **Google Colab** – Model development and training
- **Pandas** – Data handling
- **Scikit-learn** – Machine Learning
- **Joblib** – Saving and loading the trained model
- **Streamlit** – Interactive web application

## 📁 Project Structure

```text
Student-Placement-Predictor/
│
├── app.py
├── dataset.csv
├── model_training.ipynb.py
├── student_placement_model.pkl
└── README.md
```

## ⚙️ How It Works

1. Dataset is loaded and prepared in Google Colab.
2. A Machine Learning model is trained using the dataset.
3. The trained model is saved as a `.pkl` file.
4. The saved model is loaded into the Streamlit application.
5. Users enter student details through the interface.
6. The application displays the predicted placement outcome.

## ▶️ Run the Project Locally

Install the required libraries:

```bash
pip install streamlit pandas scikit-learn joblib
```

Run the application:

```bash
streamlit run app.py
```

## 🎯 Project Goal

To explore how Machine Learning can be applied to student-related data and build an interactive application that demonstrates the journey from model development to real-world use.

## 👨‍💻 Author

**AI & Data Science Student**

*Learning, building, and exploring the possibilities of Artificial Intelligence and Machine Learning.*

---

⭐ If you find this project interesting, feel free to explore the repository!
![Project Output](screenshots%20for%20output.png)
