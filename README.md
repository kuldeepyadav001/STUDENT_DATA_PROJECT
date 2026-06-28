# 🎓 Student Performance Dashboard

## 📌 Project Description
The **Student Performance Dashboard** is a full‑stack application designed to analyze, visualize, and predict student performance.  
It integrates **data engineering, statistical analysis, machine learning, and modern frontend development** into one cohesive system.

### 🔍 Users can:
- Upload and inspect student datasets  
- Clean and transform data (grades, results, performance scores)  
- Filter students (toppers, failed, low attendance, high study hours)  
- Generate reports and visualize insights with charts  
- Train a machine learning model to predict student outcomes  
- Interact with the system via a React + Vite dashboard  

---

## ✨ Features
- **Data Handling** → Load, inspect, clean, and transform datasets  
- **Filtering** → Identify toppers, failed students, low attendance, and high study hours  
- **Analysis** → Compute averages, distributions, correlations, and statistical summaries  
- **Reporting** → Generate CSV reports with key metrics  
- **Visualization** → Charts for grade distribution, pass/fail ratio, attendance vs marks, study vs marks  
- **Machine Learning** → Train and predict student grades using RandomForest with performance score included  
- **Frontend Dashboard** → Upload datasets, view tables, charts, reports, and predictions in a clean UI  

---

## 🛠️ Tech Stack

### Backend
- **Flask (Python)** → REST API with modular blueprints  
- **Pandas, NumPy** → Data cleaning, transformation, and analysis  
- **Matplotlib** → Data visualization  
- **Scikit‑learn** → Machine learning (RandomForest, Logistic Regression)  
- **Joblib** → Model persistence  

### Frontend
- **React + Vite (TypeScript)** → Fast, modern frontend framework  
- **Axios** → API communication with Flask backend  
- **Inline CSS** → Lightweight styling for components  

### Data
- **CSV files** → Input datasets and generated outputs (cleaned data, toppers, failed students, reports)  

---

## 🚀 Getting Started
### Backend
- cd backend
- pip install -r requirements.txt
- python src/main.py
### Frontend
- cd frontend
- npm install
- npm run dev


