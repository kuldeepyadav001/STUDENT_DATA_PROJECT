
from pathlib import Path
from flask import Blueprint, Response
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import io

visualize_bp = Blueprint('visualize_bp', __name__)
OUTPUT_PATH = Path(__file__).resolve().parent.parent / 'output' / 'transformed_data.csv'

def load_csv():
    try:
        df = pd.read_csv(OUTPUT_PATH)
        if df.empty:
            return None
        return df
    except (FileNotFoundError, pd.errors.EmptyDataError):
        return None


def send_figure(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format='png')
    buf.seek(0)
    plt.close(fig)
    return Response(buf.getvalue(), mimetype='image/png')

@visualize_bp.route('/charts/grades', methods=['GET'])
def grade_distribution_chart():
    df = load_csv()
    if df is None:
        return Response(status=404)
    counts = df['Grade'].value_counts()
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(list(counts.index.astype(str)), list(counts.to_numpy()), color='skyblue')
    ax.set_title('Grade Distribution')
    ax.set_xlabel('Grade')
    ax.set_ylabel('Number of Students')
    return send_figure(fig)
    
@visualize_bp.route('/charts/passfail', methods=['GET'])
def pass_fail_chart():
    df = load_csv()
    if df is None:
        return Response(status=404)
    counts = df['Result'].value_counts()
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(list(counts.to_numpy()), labels=list(counts.index.astype(str)), autopct='%1.1f%%', colors=['lightgreen', 'salmon'])
    ax.set_title('Pass vs Fail')
    return send_figure(fig)

@visualize_bp.route('/charts/attendance_vs_marks', methods=['GET'])
def attendance_vs_marks_chart():
    df = load_csv()
    if df is None:
        return Response(status=404)
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.scatter(df['Attendance'], df['Marks'], color='purple')
    ax.set_title('Attendance vs Marks')
    ax.set_xlabel('Attendance (%)')
    ax.set_ylabel('Marks')
    return send_figure(fig)

@visualize_bp.route('/charts/study_vs_marks', methods=['GET'])
def study_vs_marks_chart():
    df = load_csv()
    if df is None:
        return Response(status=404)
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.scatter(df['StudyHours'], df['Marks'], color='orange')
    ax.set_title('Study Hours vs Marks')
    ax.set_xlabel('Study Hours')
    ax.set_ylabel('Marks')
    return send_figure(fig)
