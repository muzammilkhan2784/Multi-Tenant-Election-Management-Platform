from flask import Blueprint, render_template
from app.db import get_db

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/")
def home():
    return """
    <h1>Election System</h1>
    <p>Flask is running.</p>
    <p><a href='/login'>Go to Login</a></p>
    <p><a href='/test-db'>Test Database Connection</a></p>
    """


@auth_bp.route("/login")
def login():
    return render_template("login.html")


@auth_bp.route("/test-db")
def test_db():
    db = get_db()
    with db.cursor() as cur:
        cur.execute("SELECT current_database() AS db_name, current_user AS db_user;")
        result = cur.fetchone()

    return f"""
    <h1>Database Connection Works</h1>
    <p>Database: {result['db_name']}</p>
    <p>User: {result['db_user']}</p>
    <p><a href='/'>Back Home</a></p>
    """