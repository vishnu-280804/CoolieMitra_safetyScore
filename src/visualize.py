"""
VISUALIZATION MODULE
Loads YOLO model and saves annotated image
"""

import os
import cv2
from ultralytics import YOLO
from src.safety_score import CLASS_NAMES


def visualize(model_path="../models/best.pt", image_path="../test_image.png"):
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model not found: {model_path}")

    model = YOLO(model_path)
    results = model(image_path)[0]
    img = cv2.imread(image_path)

    output_dir = "../output/inference_results"
    os.makedirs(output_dir, exist_ok=True)
    save_path = os.path.join(output_dir, "visualized.jpg")

    for box in results.boxes:
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        cls_id = int(box.cls[0])
        conf = float(box.conf[0])

        label = f"{CLASS_NAMES[cls_id]} {conf:.2f}"
        color = (255, 0, 0)

        cv2.rectangle(img, (x1, y1), (x2, y2), color, 2)
        cv2.putText(
            img, label, (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2
        )

    cv2.imwrite(save_path, img)
    print(f"[INFO] Visualization saved to {save_path}")


if __name__ == "__main__":
    visualize()
