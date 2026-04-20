# Email Classifier

A web-based email classification system that automatically categorizes emails into predefined categories (Assignment, Internship, Event, or Spam) and assigns priority levels based on email content.

## Features

- **Email Classification**: Automatically classifies emails into four categories using a rule-based classifier
- **Priority Detection**: Detects urgent emails and assigns high priority
- **Web Interface**: User-friendly frontend for email classification
- **REST API**: Backend API for programmatic access
- **Text Preprocessing**: Automatic text cleaning and preprocessing using NLTK
- **CORS Enabled**: Cross-origin requests supported for frontend-backend communication

## Project Structure

```
email-classifier/
├── backend/
│   ├── app.py                  # Flask application entry point
│   ├── requirements.txt         # Python dependencies
│   ├── model/
│   │   └── model.pkl          # Trained classifier model
│   ├── routes/
│   │   └── predict.py         # Prediction API endpoint
│   ├── services/
│   │   ├── model_service.py   # Model service logic
│   │   └── priority_service.py# Priority assignment logic
│   └── utils/
│       └── preprocess.py      # Text preprocessing utilities
├── frontend/
│   ├── index.html             # Main HTML interface
│   ├── script.js              # Frontend JavaScript
│   └── style.css              # Styling
├── data/
│   └── emails.csv             # Training dataset
├── notebooks/
│   └── exploration.ipynb      # Jupyter notebook for exploration
├── train.py                   # Model training script
└── README.md                  # This file
```

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- A modern web browser

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/email-classifier.git
   cd email-classifier
   ```

2. **Create a virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r backend/requirements.txt
   ```

## Setup & Training

1. **Train the model**
   ```bash
   python train.py
   ```
   This will:
   - Load the email dataset from `data/emails.csv`
   - Train a rule-based classifier
   - Save the model to `backend/model/model.pkl`
   - Output: "Rule-based model trained and saved."

## Running the Application

### Start the Backend Server

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Start the Flask application:
   ```bash
   python app.py
   ```

3. The server will start on `http://127.0.0.1:5000`:
   ```
   Starting Flask server...
   * Running on http://127.0.0.1:5000
   * Debug mode: on
   ```

### Access the Frontend

1. Open the frontend in your browser:
   ```
   file:///path/to/email-classifier/frontend/index.html
   ```

   **OR** serve it via a local server:
   ```bash
   cd frontend
   python -m http.server 8000
   ```
   Then open `http://localhost:8000` in your browser.

2. Enter an email subject and body in the input fields.

3. Click the **Classify** button to get predictions.

## Usage

### Web Interface

1. **Subject Input**: Enter the email subject line
2. **Body Input**: Enter the email body content
3. **Classify Button**: Click to classify the email
4. **Results**: View the predicted category and priority level

### Example Inputs and Predictions

| Subject | Body | Predicted Category | Priority |
|---------|------|-------------------|----------|
| Assignment 3 Deadline | Submit by tomorrow | Assignment | Normal |
| Internship Opportunity | Apply now at Google | Internship | Normal |
| Club Meeting | Join us for coding club | Event | Normal |
| Win a free iPhone | Click here now! | Spam | Normal |
| Urgent: Project Due | Submit your work ASAP | Assignment | High |

### API Endpoint

**POST** `/predict`

**Request Example:**
```bash
curl -X POST http://127.0.0.1:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"subject":"Assignment 3","body":"Submit by tomorrow"}'
```

**Request Body:**
```json
{
  "subject": "Assignment 3 Deadline",
  "body": "Submit by tomorrow"
}
```

**Response:**
```json
{
  "category": "Assignment",
  "priority": "Normal"
}
```

## Classification Categories

- **Assignment**: Academic assignments and deadlines
- **Internship**: Internship opportunities and job-related emails
- **Event**: Event invitations, club meetings, etc.
- **Spam**: Unsolicited emails and advertisements

## Text Preprocessing

The system automatically preprocesses email text by:
- Converting to lowercase
- Removing HTML tags
- Removing special characters
- Applying NLTK stopword removal
- Lemmatization for better matching

## Technologies Used

- **Backend**: Flask, Flask-CORS, Python
- **Frontend**: HTML5, CSS3, JavaScript
- **NLP**: NLTK (Natural Language Toolkit)
- **Data Processing**: Pandas, scikit-learn
- **Model Serialization**: Pickle

## Troubleshooting

### Backend won't start
- Ensure all dependencies are installed: `pip install -r backend/requirements.txt`
- Check if port 5000 is available or change the port in `backend/app.py`
- Verify Python version is 3.8+

### Frontend can't connect to backend
- Ensure backend is running on `http://127.0.0.1:5000`
- Check browser console for CORS errors
- Verify CORS is enabled in `backend/app.py`

### Model not found error
- Run `python train.py` from the project root to generate `backend/model/model.pkl`
- Ensure the model file exists in `backend/model/` directory

### NLTK data missing
- The application automatically downloads NLTK data on first run
- If issues persist, manually download: `python -m nltk.downloader stopwords wordnet`

## Future Improvements

- [ ] Integrate actual machine learning models (Logistic Regression, SVM, Neural Networks)
- [ ] Add more training data for better accuracy
- [ ] Implement user feedback loop for model improvement
- [ ] Add email attachment support
- [ ] Create admin dashboard for model monitoring
- [ ] Deploy to cloud platforms (AWS, Heroku, Azure)
- [ ] Add multi-language support
- [ ] Implement spam detection using advanced techniques

## Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Author

Created as a student project for email automation and machine learning.

## Support

For issues, questions, or suggestions, please open an issue on GitHub or contact the repository maintainer.

---

**Happy Classifying!** 📧
