from flask import Flask, request, jsonify, send_file
import cv2, os
from flask_cors import CORS
from datetime import datetime
from flask_jwt_extended import jwt_required, get_jwt_identity

from database import records_collection
from src.inference import SafetyInference

from flask_jwt_extended import JWTManager
from auth_routes import auth_bp

app = Flask(__name__)
CORS(app)

app.config["JWT_SECRET_KEY"] = "super-secret-key"
jwt = JWTManager(app)

# Register auth routes
app.register_blueprint(auth_bp, url_prefix="/api/auth")

# Load model once
infer_engine = SafetyInference(model_path="models/best.pt")

os.makedirs("captures/entry", exist_ok=True)
os.makedirs("captures/exit", exist_ok=True)


def capture_image(folder, uploaded_file=None):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    img_path = f"captures/{folder}/worker_{timestamp}.jpg"

    if uploaded_file:
        uploaded_file.save(img_path)
        return img_path

    cam = cv2.VideoCapture(0)
    if not cam.isOpened():
        return None

    ret, frame = cam.read()
    cam.release()

    if not ret:
        return None

    cv2.imwrite(img_path, frame)
    return img_path


# ---------------- CHECK-IN ----------------
@app.route("/checkin", methods=["POST"])
@jwt_required()
def checkin():
    worker_id = get_jwt_identity()
    file = request.files.get("image")

    img_path = capture_image("entry", file)
    result = infer_engine.run(img_path)

    records_collection.update_one(
        {"worker_id": worker_id},
        {"$set": {
            "worker_id": worker_id,
            "entry_score": result["final_safety_score"],
            "entry_image": img_path,
            "timestamp": datetime.utcnow()
        }},
        upsert=True
    )

    return jsonify({"entry_score": result["final_safety_score"]})

# ---------------- CHECK-OUT ----------------
@app.route("/checkout", methods=["POST"])
@jwt_required()
def checkout():
    worker_id = get_jwt_identity()
    file = request.files.get("image")

    img_path = capture_image("exit", file)
    result = infer_engine.run(img_path)

    record = records_collection.find_one({"worker_id": worker_id}) or {}
    entry_score = record.get("entry_score", 0)
    exit_score = result["final_safety_score"]
    avg = (entry_score + exit_score) / 2
    wage = int(500 * (avg / 100))

    records_collection.update_one(
        {"worker_id": worker_id},
        {"$set": {
            "exit_score": exit_score,
            "exit_image": img_path,
            "average_score": avg,
            "final_wage": wage,
            "annotated_image": "output/inference_results/output.jpg"
        }}
    )

    return jsonify({
        "exit_score": exit_score,
        "average_score": avg,
        "final_wage": wage
    })


# ---------------- HISTORY ----------------
@app.route("/history/<worker_id>")
def history(worker_id):
    record = records_collection.find_one({"worker_id": worker_id}, {"_id": 0})

    if not record:
        return jsonify({"error": "No records found"}), 404

    return jsonify(record)


# ---------------- ANNOTATED IMAGE ----------------
@app.route("/annotated-image")
def annotated_image():
    return send_file("output/inference_results/output.jpg", mimetype="image/jpeg")


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
