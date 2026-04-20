import pickle
import os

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

# Create model
model = RuleBasedClassifier()

# Save model
model_dir = os.path.join('backend', 'model')
os.makedirs(model_dir, exist_ok=True)
model_path = os.path.join(model_dir, 'model.pkl')
with open(model_path, 'wb') as f:
    pickle.dump(model, f)

print("Rule-based model trained and saved.")