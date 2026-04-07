from flask import Blueprint, request, jsonify
from db import get_db
import bcrypt
from utils import generate_token

auth_bp = Blueprint("auth", __name__)


# Register
@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.json
    print("DATA RECEIVED:", data)

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    # validation
    if not name or not email or not password:
        return jsonify({"error": "All fields required"}), 400

    conn = get_db()
    cursor = conn.cursor()

    # seeing if the user already exist
    existing = cursor.execute(
        "SELECT * FROM users WHERE email=?", (email,)
    ).fetchone()

    if existing:
        return jsonify({"error": "User already exists"}), 400

    try:
        # password hashing
        hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

        # inserting user
        cursor.execute(
            "INSERT INTO users (name, email, password, role) VALUES (?, ?, ?, ?)",
            (name, email, hashed, "buyer")
        )
        conn.commit()

        return jsonify({"message": "User registered successfully"})

    except Exception as e:
        print("ERROR:", e)   # to show real error in terminal
        return jsonify({"error": "Something went wrong"}), 500


# Login
@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json

    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "Email and password required"}), 400

    conn = get_db()
    cursor = conn.cursor()

    user = cursor.execute(
        "SELECT * FROM users WHERE email=?", (email,)
    ).fetchone()

    if not user:
        return jsonify({"error": "User not found"}), 404

    # Password check
    if bcrypt.checkpw(password.encode(), user["password"].encode()):
        token = generate_token(user["id"])

        return jsonify({
            "token": token,
            "name": user["name"],
            "role": user["role"]
        })

    return jsonify({"error": "Invalid credentials"}), 401