
from flask import (
    Flask, render_template, request,
    redirect, url_for, session, flash
)

from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)
from functools import wraps
from flask_wtf.csrf import CSRFProtect
import os


# Flask application setup

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY", "dev-only-change-this"
)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


# Initialize database and CSRF

db = SQLAlchemy(app)
csrf = CSRFProtect(app)


# User database model

class User(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(db.String(100), nullable=False)

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    password = db.Column(db.String(255), nullable=False)


# Registration route

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        # Check empty fields

        if not username or not email or not password or not confirm_password:
            flash("All fields are required!")
            return redirect(url_for("register"))

        # Check password length

        if len(password) < 8:
            flash("Password must contain at least 8 characters!")
            return redirect(url_for("register"))

        # Check password confirmation

        if password != confirm_password:
            flash("Passwords do not match!")
            return redirect(url_for("register"))

        # Check existing email

        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            flash("Email already registered! Please login.")
            return redirect(url_for("login"))

        # Hash password

        hashed_password = generate_password_hash(password)

        # Create new user

        new_user = User(
            username=username,
            email=email,
            password=hashed_password
        )

        db.session.add(new_user)
        db.session.commit()

        flash("Registration successful! Please login.")

        return redirect(url_for("login"))

    return render_template("register.html")


# Login route

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        # Find user

        user = User.query.filter_by(email=email).first()

        if user is None:

            flash("Email is not registered!")

            return render_template("login.html")

        # Check password

        if check_password_hash(user.password, password):

            session.clear()

            session["user_id"] = user.id

            flash("Login successful!")

            return redirect(url_for("dashboard"))

        else:

            flash("Incorrect password!")

    return render_template("login.html")
@app.route("/reset-password", methods=["GET", "POST"])

def reset_password():

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        user = User.query.filter_by(email=email).first()

        if user is None:
            flash("Email is not registered!")
            return redirect(url_for("reset_password"))

        if len(password) < 8:
            flash("Password must contain at least 8 characters!")
            return redirect(url_for("reset_password"))

        if password != confirm_password:
            flash("Passwords do not match!")
            return redirect(url_for("reset_password"))

        user.password = generate_password_hash(password)

        db.session.commit()

        flash("Password reset successful! Please login.")

        return redirect(url_for("login"))

    return render_template("reset_password.html")

# Login required decorator

def login_required(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        if "user_id" not in session:

            flash("Please login first!")

            return redirect(url_for("login"))

        return func(*args, **kwargs)

    return wrapper


# Dashboard route

@app.route("/dashboard")
@login_required
def dashboard():

    user = db.session.get(User, session["user_id"])

    if user is None:

        session.clear()

        flash("Please login again!")

        return redirect(url_for("login"))

    return render_template("dashboard.html", user=user)


# Logout route

@app.route("/logout", methods=["POST"])
@login_required
def logout():

    session.clear()

    flash("You have logged out successfully!")

    return redirect(url_for("login"))


# Create database

with app.app_context():
    db.create_all()


# Run application

if __name__ == "__main__":
    app.run(debug=True)
