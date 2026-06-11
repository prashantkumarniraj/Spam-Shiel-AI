"""
Prediction Module
Load model and vectorizer for email classification predictions
"""

import pickle
import os
from sklearn.feature_extraction.text import TfidfVectorizer


class SpamPredictor:
    """Spam email classifier predictor"""
    
    def __init__(self, model_dir='model'):
        """
        Initialize predictor with model and vectorizer
        
        Args:
            model_dir: Directory containing spam_model.pkl and vectorizer.pkl
        """
        self.model_dir = model_dir
        self.model = None
        self.vectorizer = None
        self.load_model()
    
    def load_model(self):
        """Load model and vectorizer from pickle files"""
        model_path = os.path.join(self.model_dir, 'spam_model.pkl')
        vectorizer_path = os.path.join(self.model_dir, 'vectorizer.pkl')
        
        if not os.path.exists(model_path) or not os.path.exists(vectorizer_path):
            raise FileNotFoundError(
                f"Model files not found. Please train the model first using train.py"
            )
        
        try:
            with open(model_path, 'rb') as f:
                self.model = pickle.load(f)
            
            with open(vectorizer_path, 'rb') as f:
                self.vectorizer = pickle.load(f)
        except Exception as e:
            raise Exception(f"Error loading model files: {str(e)}")
    
    def preprocess_text(self, text):
        """Basic text preprocessing"""
        if not text:
            return ""
        text = str(text).lower()
        return text
    
    def predict(self, email_text):
        """
        Predict if email is spam or not
        
        Args:
            email_text: Email content to classify
        
        Returns:
            dict with keys:
                - prediction: 'spam' or 'ham'
                - confidence: confidence percentage
                - probability_spam: probability of being spam
                - probability_ham: probability of being ham
        """
        if not email_text or not email_text.strip():
            return {
                'prediction': 'error',
                'confidence': 0,
                'probability_spam': 0,
                'probability_ham': 0,
                'message': 'Email text cannot be empty'
            }
        
        try:
            # Preprocess text
            processed_text = self.preprocess_text(email_text)
            
            # Vectorize
            X_vec = self.vectorizer.transform([processed_text])
            
            # Predict
            prediction = self.model.predict(X_vec)[0]
            probabilities = self.model.predict_proba(X_vec)[0]
            
            # Determine label
            label = 'spam' if prediction == 1 else 'ham'
            
            # Get confidence (probability of predicted class)
            confidence = max(probabilities) * 100
            
            result = {
                'prediction': label,
                'confidence': round(confidence, 2),
                'probability_spam': round(probabilities[1] * 100, 2),
                'probability_ham': round(probabilities[0] * 100, 2),
                'message': None
            }
            
            return result
        
        except Exception as e:
            return {
                'prediction': 'error',
                'confidence': 0,
                'probability_spam': 0,
                'probability_ham': 0,
                'message': f'Prediction error: {str(e)}'
            }


# Initialize global predictor
def get_predictor():
    """Get or initialize the spam predictor"""
    try:
        return SpamPredictor()
    except FileNotFoundError:
        return None
