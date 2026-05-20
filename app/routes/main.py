from flask import Blueprint, render_template

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    """Home page - shows main navigation cards."""
    return render_template("index.html")
