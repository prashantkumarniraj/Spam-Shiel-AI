"""
Analyzer Routes - Email Classification
"""

from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from models.user import db
from models.prediction import Prediction
from model.predict import SpamPredictor

analyzer_bp = Blueprint('analyzer', __name__, url_prefix='/api')

# Initialize predictor
predictor = None


def get_predictor_instance():
    """Get or initialize the predictor"""
    global predictor
    if predictor is None:
        try:
            predictor = SpamPredictor()
        except Exception as e:
            return None
    return predictor


@analyzer_bp.route('/analyze', methods=['POST'])
@login_required
def analyze_email():
    """
    Analyze email for spam
    
    Expected JSON:
    {
        "email_text": "Email content to analyze"
    }
    """
    try:
        data = request.get_json()
        email_text = data.get('email_text', '').strip()
        
        if not email_text:
            return jsonify({
                'success': False,
                'message': 'Email text cannot be empty'
            }), 400
        
        if len(email_text) > 50000:
            return jsonify({
                'success': False,
                'message': 'Email text is too long (max 50000 characters)'
            }), 400
        
        # Get predictor
        predictor = get_predictor_instance()
        if predictor is None:
            return jsonify({
                'success': False,
                'message': 'Model not available. Please contact administrator.'
            }), 500
        
        # Make prediction
        result = predictor.predict(email_text)
        
        if result['prediction'] == 'error':
            return jsonify({
                'success': False,
                'message': result['message']
            }), 500
        
        is_spam = result['prediction'] == 'spam'
        
        # Save to database
        prediction = Prediction(
            user_id=current_user.id,
            email_text=email_text,
            is_spam=is_spam,
            confidence=result['confidence'],
            probability_spam=result['probability_spam'],
            probability_ham=result['probability_ham']
        )
        
        try:
            db.session.add(prediction)
            db.session.commit()
        except Exception as e:
            db.session.rollback()
            # Still return the prediction even if database save fails
            print(f"Database error: {str(e)}")
        
        return jsonify({
            'success': True,
            'prediction': result['prediction'],
            'confidence': result['confidence'],
            'probability_spam': result['probability_spam'],
            'probability_ham': result['probability_ham'],
            'prediction_id': prediction.id
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'An error occurred: {str(e)}'
        }), 500


@analyzer_bp.route('/prediction/<int:prediction_id>', methods=['GET'])
@login_required
def get_prediction(prediction_id):
    """Get a specific prediction"""
    prediction = Prediction.query.filter_by(
        id=prediction_id,
        user_id=current_user.id
    ).first()
    
    if not prediction:
        return jsonify({'success': False, 'message': 'Prediction not found'}), 404
    
    return jsonify({
        'success': True,
        'prediction': prediction.to_dict()
    }), 200


@analyzer_bp.route('/predictions/recent', methods=['GET'])
@login_required
def get_recent_predictions():
    """Get recent predictions for current user"""
    limit = request.args.get('limit', 10, type=int)
    limit = min(limit, 100)  # Max 100
    
    predictions = Prediction.query.filter_by(user_id=current_user.id).order_by(
        Prediction.created_at.desc()
    ).limit(limit).all()
    
    return jsonify({
        'success': True,
        'predictions': [p.to_dict() for p in predictions]
    }), 200
