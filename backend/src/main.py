from flask import Flask
from load_data import load_bp
from clean_data import clean_bp
from transform import transform_bp
from analyze import analyze_bp
from report import report_bp
from ml_model import ml_bp
from visualize import visualize_bp
app = Flask(__name__)

@app.route('/')
def index():
    return "<hi>Hello, welcome to the Student Data Project API!</hi>"

app.register_blueprint(load_bp, url_prefix='/api')
app.register_blueprint(clean_bp, url_prefix='/api')
app.register_blueprint(transform_bp, url_prefix='/api')
app.register_blueprint(analyze_bp, url_prefix='/api')
app.register_blueprint(report_bp, url_prefix='/api')
app.register_blueprint(visualize_bp, url_prefix='/api')
app.register_blueprint(ml_bp, url_prefix='/api')

if __name__ == "__main__":
    app.run(debug=True)
