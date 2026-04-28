"""
Error Handlers
Custom error pages for common HTTP errors
"""
from flask import Blueprint, render_template

bp = Blueprint('errors', __name__)


@bp.app_errorhandler(404)
def not_found_error(error):
    """404 Not Found"""
    return render_template('errors/404.html'), 404


@bp.app_errorhandler(403)
def forbidden_error(error):
    """403 Forbidden"""
    return render_template('errors/403.html'), 403


@bp.app_errorhandler(500)
def internal_error(error):
    """500 Internal Server Error"""
    return render_template('errors/500.html'), 500


@bp.app_errorhandler(413)
def file_too_large(error):
    """413 Request Entity Too Large"""
    return render_template('errors/413.html'), 413
