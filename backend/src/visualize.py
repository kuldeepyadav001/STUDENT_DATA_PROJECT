
from pathlib import Path
from flask import Blueprint, Response
import pandas as pd
import matplotlib.pyplot as plt
import io

visualize_bp = Blueprint('visualize_bp', __name__)
OUTPUT_PATH = Path(__file__).resolve().parent.parent / 'output' / 'transformed_data.csv'

def load_csv():
    return pd.read_csv(OUTPUT_PATH)

@visualize_bp.route('/charts/grades', methods=['GET'])
def grade_distribution_chart():
    df=load_csv()
    plt.figure(figsize=(6,4))
    df["Grade"].value_counts().plot(kind="bar",color="skyblue")
    plt.title("Grade Distribution")
    plt.xlabel("Grade")
    plt.ylabel("Number of Students")
    # Save to buffer
    buf = io.BytesIO()
    plt.savefig(buf, format="png")
    buf.seek(0)
    return Response(buf.getvalue(), mimetype='image/png')
    
@visualize_bp.route('/charts/passfail', methods=['GET'])
def pass_fail_chart():
    df = load_csv()
    plt.figure(figsize=(6,6))
    df['Result'].value_counts().plot(kind='pie', autopct='%1.1f%%', colors=['lightgreen','salmon'])
    plt.title("Pass vs Fail")
    buf = io.BytesIO()
    plt.savefig(buf, format="png")
    buf.seek(0)
    return Response(buf.getvalue(), mimetype='image/png')

@visualize_bp.route('/charts/Attendance_vs_marks', methods=['GET'])
def Attendance_vs_marks_chart():
    df = load_csv()
    plt.figure(figsize=(6,4))
    plt.scatter(df['Attendance'], df['Marks'], color='purple')
    plt.title("Attendance vs Marks")
    plt.xlabel("Attendance (%)")
    plt.ylabel("Marks")
    buf = io.BytesIO()
    plt.savefig(buf, format="png")
    buf.seek(0)
    return Response(buf.getvalue(), mimetype='image/png')

@visualize_bp.route('/charts/study_vs_marks', methods=['GET'])
def study_vs_marks_chart():
    df = load_csv()
    plt.figure(figsize=(6,4))
    plt.scatter(df['Study Hours'], df['Marks'], color='orange')
    plt.title("Study Hours vs Marks")
    plt.xlabel("Study Hours")
    plt.ylabel("Marks")
    buf = io.BytesIO()
    plt.savefig(buf, format="png")
    buf.seek(0)
    return Response(buf.getvalue(), mimetype='image/png')    