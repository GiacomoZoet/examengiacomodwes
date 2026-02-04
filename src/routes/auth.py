from flask import (
    Flask, url_for, redirect, render_template,
    session, Blueprint, request, flash
)
from werkzeug.security import check_password_hash, generate_password_hash
from databases.databaseconnection import get_conn
import mysql.connector

auth_template = Blueprint('auth_template', __name__)


@auth_template.route("/register", methods=["GET"])
def register():
    if 'user_id' in session:
        return render_template('login.html', title="Login")
    return render_template('register.html', title="Register")


@auth_template.route("/register", methods=["POST"])
def register_form():
    username = request.form.get('username', '').strip()
    email = request.form.get('email', '').strip().lower()
    password = request.form.get('password', '')
    confirm_password = request.form.get('confirm_password', '')
    
    if not username or not email or not password or not confirm_password:
        flash("Please fill in all fields", "danger")
        return redirect(url_for('auth_template.register'))
    
    if len(password) < 6:
        flash("Password must be at least 6 characters long", "danger")
        return redirect(url_for('auth_template.register'))
    
    if password != confirm_password:
        flash("Passwords do not match", "danger")
        return redirect(url_for('auth_template.register'))
    
    try:
        password_hash = generate_password_hash(password)
        
        connection = get_conn()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
        user = cursor.fetchone()
        
        if user:
            flash("User already exists", "danger")
            return redirect(url_for('auth_template.register'))
        
        cursor.execute(
            "INSERT INTO users (username, email, password_hash) "
            "VALUES (%s, %s, %s)",
            (username, email, password_hash)
        )
        connection.commit()
        flash("Registration successful", "success")
        return redirect(url_for('auth_template.login'))
    except Exception as e:
        print("Register error:", e)
        flash("Error registering user", "danger")
        return redirect(url_for('auth_template.register'))
    finally:
        try:
            connection.close()
        except:
            pass
        

@auth_template.route("/login", methods=["GET"])
def login():
    if 'user_id' in session:
        flash("User already logged in", "info")
        return render_template('inicio.html', title="Inicio")
    return render_template('login.html', title="Login")


@auth_template.route("/login", methods=["POST"])
def login_form():
    email = request.form.get('email', '').strip().lower()
    password = request.form.get('password', '')
    
    if not email or not password:
        flash("Please fill in all fields", "danger")
        return redirect(url_for('auth_template.login'))
    
    try:
        connection = get_conn()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
        user = cursor.fetchone()

        if not user:
            flash("Check details and try again", "danger")
            return redirect(url_for('auth_template.login'))

        if not check_password_hash(user['password_hash'], password):
            flash("Check details and try again", "danger")
            return redirect(url_for('auth_template.login'))
        
        session['user_id'] = user.get("ID") or user.get("id")
        session['username'] = user['username']
        
        flash("User logged in successfully", "success")
        return redirect(url_for('inicio'))
    except Exception as e:
        print("Login error:", e)
        flash("Error logging in user", "danger")
        return redirect(url_for('auth_template.login'))
    finally:
        try:
            connection.close()
        except:
            pass


# @auth_template.route("/logout", methods=["GET"])
# def login():
#     if 'user_id' not in session:
#         flash("User already logged out", "info")
#         return render_template('login.html', title="Inicio")
#     return render_template('login.html', title="Login")

# @auth_template.route("/logout", methods=["POST"])
# def login_form():
#     session.clear()
#     flash("session cleared")
#     return render_template('login.html', title="Login")