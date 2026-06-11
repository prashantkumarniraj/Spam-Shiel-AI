"""
Prediction Model
"""

from datetime import datetime
from models.user import db


class Prediction(db.Model):
    """Prediction history model"""
    
    __tablename__ = 'predictions'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    email_text = db.Column(db.Text, nullable=False)
    is_spam = db.Column(db.Boolean, nullable=False)
    confidence = db.Column(db.Float, nullable=False)
    probability_spam = db.Column(db.Float, nullable=False)
    probability_ham = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    
    def __repr__(self):
        return f'<Prediction {self.id} - {"Spam" if self.is_spam else "Ham"}>'
    
    def to_dict(self):
        """Convert prediction to dictionary"""
        return {
            'id': self.id,
            'is_spam': self.is_spam,
            'confidence': self.confidence,
            'probability_spam': self.probability_spam,
            'probability_ham': self.probability_ham,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S'),
            'email_preview': self.email_text[:100] + '...' if len(self.email_text) > 100 else self.email_text
        }
