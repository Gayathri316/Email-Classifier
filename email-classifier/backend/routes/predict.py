from flask import Blueprint, request, jsonify
import pickle
import os
from utils.preprocess import clean_text

predict_bp = Blueprint('predict', __name__)

class RuleBasedClassifier:
    def predict(self, X):
        predictions = []
        for text in X:
            text_lower = text.lower()
            if 'assignment' in text_lower:
                predictions.append('Assignment')
            elif 'internship' in text_lower or 'apply' in text_lower:
                predictions.append('Internship')
            elif 'club' in text_lower or 'event' in text_lower or 'join' in text_lower:
                predictions.append('Event')
            else:
                predictions.append('Spam')
        return predictions

model = RuleBasedClassifier()

@predict_bp.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    subject = data.get('subject', '')
    body = data.get('body', '')

    # Combine subject and body
    text = subject + ' ' + body
    cleaned_text = clean_text(text)

    # Predict category
    category = model.predict([cleaned_text])[0]

    # For priority, let's assume a simple logic: if 'urgent' in text, high, else normal
    priority = 'High' if 'urgent' in cleaned_text.lower() else 'Normal'

    return jsonify({'category': category, 'priority': priority})