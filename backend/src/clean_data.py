
from pathlib import Path
from flask import Blueprint, jsonify
import pandas as pd

clean_bp = Blueprint('clean_bp', __name__)

DATA_PATH = Path(__file__).resolve().parent.parent / 'data' / 'student_dataset_v2.csv'
OUTPUT_DIR = Path(__file__).resolve().parent.parent / 'output'
CLEAR_PATH = OUTPUT_DIR / 'clear.csv'

@clean_bp.route('/clean', methods=['GET'])
def clean():
    df = pd.read_csv(DATA_PATH)
    df.drop_duplicates(inplace=True)
    df=df.dropna()
    df=df[(df['Attendance']>=0) & (df['Attendance']<=100) ]
    df=df[df['StudyHours']>=0]
    df=df[(df['Marks']>=0) & (df['Marks']<=100)]
    
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(CLEAR_PATH, index=False)
    return jsonify({
        "message":"data cleard successfuly","row":len(df)
    })
    
    