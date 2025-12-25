from flask import Blueprint, request, jsonify
from flask_bcrypt import Bcrypt
from flask_jwt_extended import create_access_token
from database import workers_collection   # ✅ FIXED

auth_bp = Blueprint("auth", __name__)
bcrypt = Bcrypt()

# ---------------- SIGNUP ----------------
@auth_bp.route("/signup", methods=["POST"])
def signup():
    data = request.json

    name = data.get("name")
    worker_id = data.get("worker_id")
    password = data.get("password")

    if not all([name, worker_id, password]):
        return jsonify({"error": "All fields required"}), 400

    if workers_collection.find_one({"worker_id": worker_id}):
        return jsonify({"error": "Worker already exists"}), 400

    hashed_pw = bcrypt.generate_password_hash(password).decode("utf-8")

    workers_collection.insert_one({
        "name": name,
        "worker_id": worker_id,
        "password": hashed_pw
    })

    return jsonify({"message": "Signup successful"}), 201


# ---------------- LOGIN ----------------
@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json

    worker_id = data.get("worker_id")
    password = data.get("password")

    worker = workers_collection.find_one({"worker_id": worker_id})

    if not worker or not bcrypt.check_password_hash(worker["password"], password):
        return jsonify({"error": "Invalid credentials"}), 401

    token = create_access_token(identity=worker_id)

    return jsonify({
        "message": "Login successful",
        "access_token": token,
        "worker_id": worker_id
    })
