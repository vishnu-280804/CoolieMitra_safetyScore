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
# ---------------- CHECK-IN ----------------
@app.route("/checkin", methods=["POST"])
@jwt_required()
def checkin():
    worker_id = get_jwt_identity()
    file = request.files.get("image")

    if not file:
        return jsonify({"error": "No image uploaded"}), 400

    # Save image using your helper function
    img_path = capture_image("entry", file)

    # Run inference
    result = infer_engine.run(img_path)

    # Save ALL PPE DATA into database
    records_collection.update_one(
        {"worker_id": worker_id},
        {
            "$set": {
                "worker_id": worker_id,
                "entry_score": result["final_safety_score"],
                "entry_image": img_path,
                "timestamp": datetime.utcnow(),

                # 🔥 NEW: Save full PPE breakdown
                "present_items": result.get("present_items", []),
                "missing_items": result.get("missing_items", []),
                "violations": result.get("violations", []),
                "environment": result.get("environment", []),
                "detections": result.get("detections", [])
            }
        },
        upsert=True
    )

    # Return full PPE data to frontend also
    return jsonify({
        "entry_score": result["final_safety_score"],
        "present_items": result.get("present_items", []),
        "missing_items": result.get("missing_items", []),
        "violations": result.get("violations", []),
        "environment": result.get("environment", []),
        "detections": result.get("detections", [])
    })


# ---------------- CHECK-OUT ----------------
# ---------------- CHECK-OUT ----------------
@app.route("/checkout", methods=["POST"])
@jwt_required()
def checkout():
    worker_id = get_jwt_identity()
    file = request.files.get("image")

    img_path = capture_image("exit", file)
    result = infer_engine.run(img_path)

    # fetch entry details
    record = records_collection.find_one({"worker_id": worker_id}) or {}
    entry_score = record.get("entry_score", 0)

    exit_score = result["final_safety_score"]
    avg = (entry_score + exit_score) / 2
    wage = int(500 * (avg / 100))

    # Save ALL PPE data for checkout too
    records_collection.update_one(
        {"worker_id": worker_id},
        {"$set": {
            "exit_score": exit_score,
            "exit_image": img_path,
            "average_score": avg,
            "final_wage": wage,
            "annotated_image": "output/inference_results/output.jpg",

            # 🔥 NEW (optional but recommended)
            "present_items_exit": result.get("present_items", []),
            "missing_items_exit": result.get("missing_items", []),
            "violations_exit": result.get("violations", []),
            "environment_exit": result.get("environment", []),
            "detections_exit": result.get("detections", [])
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

# ---------------- PDF REPORT ----------------
# ---------------- PDF REPORT ----------------
from src.utils.pdf_report import generate_pdf_report
from src.utils.email_sender import send_report_email

@app.route("/send_report", methods=["POST"])
@jwt_required()
def send_report():
    worker_id = get_jwt_identity()
    req = request.get_json()
    email = req.get("email")

    if not email:
        return jsonify({"error": "Email is required"}), 400

    session = records_collection.find_one({"worker_id": worker_id})
    if not session:
        return jsonify({"error": "No session data found"}), 404

    # 🔥 FULL PPE DATA sent to PDF & email
    data = {
        "entry_score": session.get("entry_score", "-"),
        "exit_score": session.get("exit_score", "-"),
        "average_score": session.get("average_score", "-"),
        "final_wage": session.get("final_wage", "-"),

        # NEW:
        "present_items": session.get("present_items", []),
        "missing_items": session.get("missing_items", []),
        "violations": session.get("violations", []),
        "environment": session.get("environment", []),
        "detections": session.get("detections", []),

        # Exit PPE (optional)
        "present_items_exit": session.get("present_items_exit", []),
        "missing_items_exit": session.get("missing_items_exit", []),
        "violations_exit": session.get("violations_exit", []),
        "environment_exit": session.get("environment_exit", []),
        "detections_exit": session.get("detections_exit", []),
    }

    os.makedirs("uploaded", exist_ok=True)

    pdf_path = f"uploaded/report_{worker_id}.pdf"
    generate_pdf_report(pdf_path, data)

    success = send_report_email(email, pdf_path)

    if success:
        return jsonify({"message": "Email sent successfully"}), 200
    else:
        return jsonify({"error": "Failed to send email"}), 500


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)

