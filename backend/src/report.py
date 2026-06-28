
from pathlib import Path
from flask import Blueprint, jsonify
import pandas as pd

report_bp = Blueprint('report_bp', __name__)
OUTPUT_DIR = Path(__file__).resolve().parent.parent / 'output'
TRANSFORMED_PATH = OUTPUT_DIR / 'transformed_data.csv'
REPORT_PATH = OUTPUT_DIR / 'report.csv'

@report_bp.route('/report', methods=['GET'])
def generate_report():
    df = pd.read_csv(TRANSFORMED_PATH)
    report = {
        "total_students": len(df),
        "passed_students": int((df['Result'] == 'PASS').sum()),
        "failed_students": int((df['Result'] == 'FAIL').sum()),
        "highest_marks": df['Marks'].max(),
        "lowest_marks": df['Marks'].min(),
        "average_marks": df['Marks'].mean(),
        "average_attendance": df['Attendance'].mean(),
        "average_Attendance": df['Attendance'].mean(),
        "grade_distribution": df['Grade'].value_counts().to_dict()
    }
    OUTPUT_DIR.mkdir(exist_ok=True)
    pd.DataFrame([report]).to_csv(REPORT_PATH, index=False)
    return jsonify({"message": "Report generated", "report": report})