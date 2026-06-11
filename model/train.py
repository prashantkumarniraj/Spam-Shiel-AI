"""
Machine Learning Model Training Script
Train the spam classification model and save it for predictions
"""

import pandas as pd
import numpy as np
import pickle
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
import warnings

warnings.filterwarnings('ignore')


def load_data(filepath):
    """Load email dataset from CSV"""
    print("Loading dataset...")
    df = pd.read_csv(filepath)
    print(f"Dataset loaded: {len(df)} samples")
    return df


def preprocess_text(text):
    """Basic text preprocessing"""
    if pd.isna(text):
        return ""
    text = str(text).lower()
    return text


def train_model(dataset_path='dataset/emails.csv', model_dir='model'):
    """
    Train the spam classification model
    
    Args:
        dataset_path: Path to the CSV file with email data
        model_dir: Directory to save model and vectorizer
    """
    
    # Create model directory if it doesn't exist
    os.makedirs(model_dir, exist_ok=True)
    
    # Load data
    df = load_data(dataset_path)
    
    # Preprocess text
    print("Preprocessing text...")
    df['text_processed'] = df['text'].apply(preprocess_text)
    
    # Convert labels to binary (0 for ham, 1 for spam)
    print("Encoding labels...")
    df['label_encoded'] = (df['label'] == 'spam').astype(int)
    
    X = df['text_processed']
    y = df['label_encoded']
    
    # Split data
    print("Splitting data into training and testing sets...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # Vectorize text using TF-IDF
    print("Vectorizing text using TF-IDF...")
    vectorizer = TfidfVectorizer(
        max_features=5000,
        min_df=2,
        max_df=0.8,
        ngram_range=(1, 2),
        stop_words='english'
    )
    
    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)
    
    # Train Logistic Regression model
    print("Training Logistic Regression model...")
    model = LogisticRegression(
        max_iter=1000,
        random_state=42,
        solver='lbfgs',
        class_weight='balanced'
    )
    
    model.fit(X_train_vec, y_train)
    
    # Evaluate model
    print("\nEvaluating model...")
    y_pred = model.predict(X_test_vec)
    y_pred_proba = model.predict_proba(X_test_vec)
    
    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred)
    recall = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    
    print(f"Accuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print(f"F1-Score:  {f1:.4f}")
    
    # Confusion Matrix
    cm = confusion_matrix(y_test, y_pred)
    print(f"\nConfusion Matrix:")
    print(f"True Negatives:  {cm[0][0]}")
    print(f"False Positives: {cm[0][1]}")
    print(f"False Negatives: {cm[1][0]}")
    print(f"True Positives:  {cm[1][1]}")
    
    # Save model
    model_path = os.path.join(model_dir, 'spam_model.pkl')
    print(f"\nSaving model to {model_path}...")
    with open(model_path, 'wb') as f:
        pickle.dump(model, f)
    
    # Save vectorizer
    vectorizer_path = os.path.join(model_dir, 'vectorizer.pkl')
    print(f"Saving vectorizer to {vectorizer_path}...")
    with open(vectorizer_path, 'wb') as f:
        pickle.dump(vectorizer, f)
    
    print("\nModel training complete!")
    return model, vectorizer, accuracy


if __name__ == '__main__':
    train_model()
