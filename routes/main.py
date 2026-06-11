"""
Main Routes - Dashboard and General Pages
"""

from flask import Blueprint, render_template, jsonify, request
from flask_login import login_required, current_user
from models.user import User
from models.prediction import Prediction

main_bp = Blueprint('main', __name__, url_prefix='')


@main_bp.route('/dashboard')
@login_required
def dashboard():
    """Dashboard page with statistics"""
    total_analyses = current_user.get_prediction_count()
    total_spam = current_user.get_spam_count()
    total_safe = current_user.get_ham_count()
    
    # Get recent predictions
    recent_predictions = Prediction.query.filter_by(user_id=current_user.id).order_by(
        Prediction.created_at.desc()
    ).limit(5).all()
    
    spam_percentage = 0
    if total_analyses > 0:
        spam_percentage = round((total_spam / total_analyses) * 100, 1)
    
    return render_template(
        'dashboard.html',
        total_analyses=total_analyses,
        total_spam=total_spam,
        total_safe=total_safe,
        spam_percentage=spam_percentage,
        recent_predictions=recent_predictions
    )


@main_bp.route('/api/dashboard-stats')
@login_required
def get_dashboard_stats():
    """API endpoint for dashboard statistics (for AJAX updates)"""
    total_analyses = current_user.get_prediction_count()
    total_spam = current_user.get_spam_count()
    total_safe = current_user.get_ham_count()
    
    spam_percentage = 0
    if total_analyses > 0:
        spam_percentage = round((total_spam / total_analyses) * 100, 1)
    
    return jsonify({
        'total_analyses': total_analyses,
        'total_spam': total_spam,
        'total_safe': total_safe,
        'spam_percentage': spam_percentage
    })


@main_bp.route('/analyzer')
@login_required
def analyzer():
    """Email analyzer page"""
    return render_template('analyzer.html')


@main_bp.route('/history')
@login_required
def history():
    """Prediction history page"""
    page = 1
    per_page = 20
    
    # Get pagination from query params
    try:
        page = int(request.args.get('page', 1))
        if page < 1:
            page = 1
    except ValueError:
        page = 1
    
    # Get predictions
    predictions_query = Prediction.query.filter_by(user_id=current_user.id).order_by(
        Prediction.created_at.desc()
    )
    
    pagination = predictions_query.paginate(page=page, per_page=per_page)
    predictions = pagination.items
    
    return render_template(
        'history.html',
        predictions=predictions,
        pagination=pagination,
        page=page
    )
