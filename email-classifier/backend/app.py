import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from flask import Flask
from flask_cors import CORS
from routes.predict import predict_bp
app = Flask(__name__)
CORS(app)

app.register_blueprint(predict_bp)

if __name__ == "__main__":
    print("Starting Flask server...")   # 👈 ADD THIS
    app.run(debug=True)