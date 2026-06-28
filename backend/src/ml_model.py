
from flask import Blueprint, jsonify, request
import pandas as pd
import joblib
from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split


ml_bp = Blueprint('ml_bp', __name__)

OUTPUT_PATH = Path(__file__).resolve().parent.parent / 'output' / 'transformed_data.csv'
OUTPUT_DIR = Path(__file__).resolve().parent.parent / 'output'

@ml_bp.route('/ml/train', methods=['GET'])
def train_model():
    if not OUTPUT_PATH.exists():
        return jsonify({"error": f"Training data not found at {OUTPUT_PATH}"}), 500

    df = pd.read_csv(OUTPUT_PATH)
    X = df[['StudyHours', 'Attendance', 'Marks', 'Performance']]
    y = df['Grade']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestClassifier()
    model.fit(X_train, y_train)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    model_file = OUTPUT_DIR / 'student_model.pkl'
    joblib.dump(model, model_file)
    accuracy = model.score(X_test, y_test)

    return jsonify({"message": "Model trained and saved", "accuracy": accuracy})

@ml_bp.route('/ml/predict', methods=['POST'])
def predict_grade():
    data = request.json or {}
    features = [
        data.get('studyhours'),
        data.get('attendance'),
        data.get('marks'),
        data.get('performance')
    ]
    if None in features:
        return jsonify({"error": "Request JSON must include studyhours, attendance, marks, and performance."}), 400

    model_file = OUTPUT_DIR / 'student_model.pkl'
    if not model_file.exists():
        return jsonify({"error": "Trained model not found. Run /ml/train first."}), 500

    model = joblib.load(model_file)
    prediction = model.predict([features])
    return jsonify({"predicted_grade": prediction[0]})