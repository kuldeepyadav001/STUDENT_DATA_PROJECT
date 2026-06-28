
from pathlib import Path
from flask import Blueprint, jsonify
import pandas as pd

analyze_bp = Blueprint('analyze_bp', __name__)
OUTPUT_PATH = Path(__file__).resolve().parent.parent / 'output' / 'transformed_data.csv'

def load_transformed_data():
    try:
        df = pd.read_csv(OUTPUT_PATH)
        if df.empty:
            return None
        return df
    except (FileNotFoundError, pd.errors.EmptyDataError):
        return None

@analyze_bp.route('/analyze/summary', methods=['GET'])
def summary_analysis():
    df = load_transformed_data()
    if df is None:
        return jsonify({"error": "Transformed data not available"}), 400
    return jsonify({
        "average_marks": df['Marks'].mean(),
        "highest_marks": df['Marks'].max(),
        "lowest_marks": df['Marks'].min(),
        "avg_Attendance": df['Attendance'].mean(),
        "avg_study_hours": df['StudyHours'].mean(),
        "pass_percentage": (df['Result'].value_counts().get('PASS',0)/len(df))*100,
        "fail_percentage": (df['Result'].value_counts().get('FAIL',0)/len(df))*100,
        "grade_distribution": df['Grade'].value_counts().to_dict()
    })
    
@analyze_bp.route('/analyze/sort/<by>', methods=['GET'])
def sort_data(by):
    df = load_transformed_data()
    if df is None:
        return jsonify({"error": "Transformed data not available"}), 400
    if by in df.columns:
        sorted_df = df.sort_values(by=by, ascending=False)
        return jsonify(sorted_df.to_dict(orient='records'))
    return jsonify({"error": "Invalid sort column"}), 400
        

@analyze_bp.route('/analyze/stats', methods=['GET'])
def stats_data():
    df = load_transformed_data()
    if df is None:
        return jsonify({"error": "Transformed data not available"}), 400
    return jsonify({
        "mean": df.mean(numeric_only=True).to_dict(),
        "median": df.median(numeric_only=True).to_dict(),
        "mode": df.mode().iloc[0].to_dict(),
        "std_dev": df.std(numeric_only=True).to_dict(),
        "variance": df.var(numeric_only=True).to_dict(),
        "correlation": df.corr(numeric_only=True).to_dict()
    })        
    
@analyze_bp.route('/analyze/group', methods=['GET'])
def group_data():
    df = load_transformed_data()
    if df is None:
        return jsonify({"error": "Transformed data not available"}), 400
    grouped = df.groupby('Grade').agg({
        'Marks': 'mean',
        'Attendance': 'mean',
        'ID': 'count'
    }).rename(columns={'ID': 'count'}).reset_index()
    return jsonify(grouped.to_dict(orient='records'))    