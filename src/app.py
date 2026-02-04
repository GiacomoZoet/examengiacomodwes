from flask import Flask, jsonify, url_for, render_template, redirect
from routes.auth import auth_template
from routes.request import characters_bp
from dotenv import load_dotenv
import os


app = Flask(__name__)
app.secret_key = os.getenv("SECRETKEY")
app.register_blueprint(auth_template)
app.register_blueprint(characters_bp)


@app.route("/")
def index():
    return "OK"

@app.route("/about")
def about():
    return url_for('about.html', title="about"), 200

@app.route("/404")
def err():
    return jsonify({"Error": "404"}), 404

app.run(debug=True, host="0.0.0.0", port=5001)