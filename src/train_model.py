"""
YOLOv8 CNN TRAINING MODULE
(Used later in Google Colab)
"""

import os
import shutil
import torch
from ultralytics import YOLO


class SafetyCNNTrainer:
    def __init__(self, data_config_path, model_size="yolov8n.pt"):
        self.data_config = data_config_path
        self.model = YOLO(model_size)

    def train(self, epochs=10, batch=8, imgsz=640):
        device = 0 if torch.cuda.is_available() else "cpu"

        print("\n🚀 Starting Training...\n")

        self.model.train(
            data=self.data_config,
            epochs=epochs,
            imgsz=imgsz,
            batch=batch,
            device=device,
            patience=5,
            workers=0
        )

        best_path = "runs/detect/train/weights/best.pt"
        if os.path.exists(best_path):
            os.makedirs("../models", exist_ok=True)
            shutil.copy(best_path, "../models/best.pt")
            print("\n✅ Model saved to models/best.pt")


if __name__ == "__main__":
    trainer = SafetyCNNTrainer(
        data_config_path="../configs/data.yaml",
        model_size="yolov8n.pt"
    )

    trainer.train(epochs=8)
