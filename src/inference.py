import os
import cv2
from ultralytics import YOLO
from src.safety_score import SafetyScoreEngine, CLASS_NAMES


class SafetyInference:
    def __init__(self, model_path="models/best.pt"):
        model_path = os.path.abspath(model_path)

        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model not found at: {model_path}")

        print(f"[INFO] Loading model from {model_path}")
        self.model = YOLO(model_path)
        self.score_engine = SafetyScoreEngine()

    def run(self, image_path):
        image_path = os.path.abspath(image_path)

        if not os.path.exists(image_path):
            raise FileNotFoundError(f"Image not found at: {image_path}")

        print(f"[INFO] Running inference on {image_path}")

        results = self.model(image_path, conf=0.25)[0]

        print(f"[DEBUG] YOLO boxes: {results.boxes}")

        img = cv2.imread(image_path)
        detections = []

        output_dir = os.path.abspath("output/inference_results")
        os.makedirs(output_dir, exist_ok=True)
        save_path = os.path.join(output_dir, "output.jpg")

        # ----------------------------------
        # NEW feature data containers
        # ----------------------------------
        present_items = []
        missing_items = []
        violations = []
        environment = []
        detected_classes = []
        # ----------------------------------

        if results.boxes is not None:
            for box in results.boxes:
                cls_id = int(box.cls[0])
                conf = float(box.conf[0])
                cls_name = CLASS_NAMES[cls_id]

                detections.append((cls_id, conf))
                detected_classes.append(cls_name)

                x1, y1, x2, y2 = map(int, box.xyxy[0])
                label = f"{cls_name} {conf:.2f}"
                color = (0, 255, 0) if "NO-" not in cls_name else (0, 0, 255)

                cv2.rectangle(img, (x1, y1), (x2, y2), color, 2)
                cv2.putText(
                    img,
                    label,
                    (x1, max(y1 - 10, 20)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    color,
                    2
                )

        print(f"[DEBUG] Total detections: {len(detections)}")

        # SAFETY SCORE
        score = self.score_engine.compute_score(detections)

        # ---------------------------------------
        # NEW LOGIC: PPE Breakdown Extraction
        # ---------------------------------------

        # PPE Present
        for item in ["Hardhat", "Mask", "Safety Vest"]:
            if item in detected_classes:
                present_items.append(item)

        # PPE Violations / Missing
        for item in ["NO-Hardhat", "NO-Mask", "NO-Safety Vest"]:
            if item in detected_classes:
                violations.append(item)
                missing_items.append(item.replace("NO-", ""))

        # Environment Objects
        for item in ["Person", "Safety Cone", "machinery", "vehicle"]:
            if item in detected_classes:
                environment.append(item)

        # ---------------------------------------

        cv2.imwrite(save_path, img)

        print(f"[INFO] Final Safety Score: {score}")

        # ---------------------------------------
        # FINAL JSON OUTPUT (EXTENDED)
        # ---------------------------------------
        return {
            "detections": [
                {"class": CLASS_NAMES[c], "confidence": conf}
                for c, conf in detections
            ],
            "final_safety_score": score,
            "present_items": present_items,
            "missing_items": missing_items,
            "violations": violations,
            "environment": environment
        }
