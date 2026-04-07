from flask import Blueprint, request, jsonify
from db import get_db
from utils import decode_token

fav_bp = Blueprint("fav", __name__)

def get_user_id(req):
    token = req.headers.get("Authorization").split(" ")[1]
    data = decode_token(token)
    return data["user_id"]

@fav_bp.route("/favourites", methods=["GET"])
def get_favourites():
    user_id = get_user_id(request)

    conn = get_db()
    favs = conn.execute("SELECT * FROM favourites WHERE user_id=?", (user_id,)).fetchall()

    return jsonify([dict(f) for f in favs])


@fav_bp.route("/favourites", methods=["POST"])
def add_favourite():
    user_id = get_user_id(request)
    data = request.json

    conn = get_db()
    conn.execute("INSERT INTO favourites (user_id, property_name) VALUES (?, ?)",
                 (user_id, data["property_name"]))
    conn.commit()

    return jsonify({"message": "Added"})


@fav_bp.route("/favourites/<int:id>", methods=["DELETE"])
def delete_favourite(id):
    user_id = get_user_id(request)

    conn = get_db()
    fav = conn.execute("SELECT * FROM favourites WHERE id=?", (id,)).fetchone()

    if fav["user_id"] != user_id:
        return jsonify({"error": "Unauthorized"}), 403

    conn.execute("DELETE FROM favourites WHERE id=?", (id,))
    conn.commit()

    return jsonify({"message": "Deleted"})