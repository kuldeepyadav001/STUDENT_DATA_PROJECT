
from pathlib import Path
from flask import Blueprint, jsonify
import pandas as pd

load_bp = Blueprint('load_bp', __name__)
DATA_PATH = Path(__file__).resolve().parent.parent / 'data' / 'student_dataset_v2.csv'
def load_csv():
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"CSV not found at {DATA_PATH}")
    return pd.read_csv(DATA_PATH)


@load_bp.route('/load', methods=['GET'])
def load_csv_route():
    try:
        df = load_csv()
    except FileNotFoundError as e:
        return jsonify({"error": str(e)}), 500
    return jsonify({
        "shape": df.shape ,
        "columns": df.columns.tolist(),
        "head": df.head(5).to_dict(orient='records'),
        "tail": df.tail(5).to_dict(orient='records'),
        "dtypes": df.dtypes.astype(str).to_dict()
    })

@load_bp.route('/inspect', methods=['GET'])
def inspect():
    try:
        df = load_csv()
    except FileNotFoundError as e:
        return jsonify({"error": str(e)}), 500
    return jsonify({
        "missing_values": df.isnull().sum().to_dict(),
        "duplicates": int(df.duplicated().sum()),
        "stats": df.describe().to_dict()
    })
