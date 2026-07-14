# 🤖 AI Team Recommendation System

## 📌 Overview

The AI Team Recommendation System is a Flask-based web application that helps project managers identify the most suitable employees for a software project based on required technical and soft skills.

The system compares project requirements with employee profiles stored in a dataset and recommends the best team by calculating a suitability score.

---

## 🚀 Features

- Project requirement input
- Department-wise employee filtering
- Employee availability checking
- Skill-based team recommendation
- Overall team success prediction
- User-friendly web interface using Flask
- Responsive HTML & CSS frontend

---

## 🛠️ Technologies Used

- Python
- Flask
- Pandas
- HTML5
- CSS3
- VS Code
- Git & GitHub

---

## 📂 Project Structure

```
AI-Team-Recommendation-System/
│
├── app.py
├── employee_dataset.csv
├── requirements.txt
├── README.md
│
├── templates/
│   ├── index.html
│   └── result.html
│
└── static/
    └── style.css
```

---

## 📊 Dataset

The dataset contains employee information including:

- Employee ID
- Employee Name
- Department
- Python Skill
- Java Skill
- SQL Skill
- Machine Learning Skill
- Communication Skill
- Leadership
- Problem Solving
- Experience
- Availability

---

## ⚙️ How It Works

1. Manager enters project requirements.
2. Selects the required department.
3. Specifies the required team size.
4. The system filters available employees.
5. Calculates a suitability score based on skill matching.
6. Recommends the best employees for the project.
7. Displays the overall team success percentage.

---

## 📸 Screenshots

### Home Page
- Project requirement form
- Department selection
- Skill inputs
- Team size selection

### Result Page
- Recommended employees
- Suitability scores
- Overall team success

---

## ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/AI-Team-Recommendation-System.git
```

Move into the project folder:

```bash
cd AI-Team-Recommendation-System
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 💡 Future Enhancements

- Machine Learning based employee ranking
- Employee login system
- Admin dashboard
- Project history
- Skill analytics dashboard
- Team performance prediction
- Bootstrap responsive UI
- Database integration using MySQL

---

## 👨‍💻 Author

**Shaik Nuzha Banu**

B.Tech – Computer Science (Data Science)

---

## 📄 License

This project is created for educational and learning purposes.