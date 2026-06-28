
from pathlib import Path
from flask import Blueprint, jsonify
import pandas as pd

transform_bp = Blueprint('transform_bp', __name__)

INPUT_PATH = Path(__file__).resolve().parent.parent / 'output' / 'clear.csv'
OUTPUT_DIR = Path(__file__).resolve().parent.parent / 'output'

@transform_bp.route('/transform', methods=['GET'])
def transform():
    df = pd.read_csv(INPUT_PATH)

    def grade(marks):
        if marks >= 90:
            return 'A'
        elif marks >= 75:
            return 'B'
        elif marks >= 60:
            return 'C'
        elif marks >= 40:
            return 'D'
        else:
            return 'F'
    df['Grade'] = df['Marks'].apply(grade)
    df['Result'] = df['Marks'].apply(lambda z: 'PASS' if z >= 40 else 'FAIL')
    df['Performance'] = (0.5 * df['Marks'] + 0.3 * df['Attendance'] + 0.2 * df['StudyHours'])

    OUTPUT_DIR.mkdir(exist_ok=True)
    df.to_csv(OUTPUT_DIR / 'transformed_data.csv', index=False)

    topper = df.sort_values(by='Performance', ascending=False).head(20)
    topper.to_csv(OUTPUT_DIR / 'toppers.csv', index=False)

    fail = df[df['Result'] == 'FAIL']
    fail.to_csv(OUTPUT_DIR / 'failed_student.csv', index=False)

    low_atten = df[df['Attendance'] < 75]
    low_atten.to_csv(OUTPUT_DIR / 'low_Attendance.csv', index=False)

    h_study = df[df['StudyHours'] > 8]
    h_study.to_csv(OUTPUT_DIR / 'high_study.csv', index=False)

    return jsonify({
        'message': 'Data transformed and filtered',
        'files_created': [
            'transformed_data.csv',
            'toppers.csv',
            'failed_student.csv',
            'low_Attendance.csv',
            'high_study.csv'
        ]
    })
    