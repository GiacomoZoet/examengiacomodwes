from flask import Blueprint, jsonify, session, render_template, redirect, url_for
from databases.databaseconnection import get_conn
import random
import requests

characters_bp = Blueprint('characters_bp', __name__)

API_URL = 'https://futuramaapi.com/api/characters'

@characters_bp.route("/inicio", methods=["GET"])
def inicio():
    user_id = session.get("user_id")
    if not user_id:
        return redirect(url_for("auth_template.login"))

    conn = get_conn()
    cur = conn.cursor(dictionary=True)
    cur.execute(
        "SELECT name, species, image_url FROM user_characters WHERE user_id = %s",
        (user_id,)
    )
    chars = cur.fetchall()
    conn.close()

    return render_template("inicio.html", title="Inicio", characters=chars)

@characters_bp.route("/api/futurama/random", methods=["POST"])
def get_random_characters():
    resp = requests.get(API_URL)
    if resp.status_code != 200:
        return jsonify({"error": "futurama api error"}), 502
    
    all_chars = resp.json()
    
    if len(all_chars) <= 5:
        chosen = all_chars
    else:
        chosen = random.sample(all_chars, 5)
        
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"error": "User not logged in"}), 401
    
    conn = get_conn()
    cur = conn.cursor()
    
    for c in chosen:
        name = c.get("name")
        species = c.get("species")
        image = c.get("image")
        
        cur.execute(
            "INSERT INTO user_characters (user_id, name, species, image_url) "
            "VALUES (%s, %s, %s, %s)",
            (user_id, name, species, image)
        )
    
    conn.commit()
    conn.close()
    
    return jsonify({"saved": chosen}), 201
