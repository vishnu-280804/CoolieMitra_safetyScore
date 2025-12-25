CLASS_NAMES = [
    "Hardhat",
    "Mask",
    "NO-Hardhat",
    "NO-Mask",
    "NO-Safety Vest",
    "Person",
    "Safety Cone",
    "Safety Vest",
    "machinery",
    "vehicle"
]

SAFETY_WEIGHTS = {
    "Hardhat": 25,
    "Mask": 10,
    "Safety Vest": 20,
    "NO-Hardhat": -40,
    "NO-Mask": -15,
    "NO-Safety Vest": -30
}


class SafetyScoreEngine:
    BASE_SCORE = 50

    def compute_score(self, detections):
        """
        detections: list of (class_id, confidence)
        Logic:
        - Count PPE presence ONCE per image
        - Avoid multiplying penalties per box
        """

        if not detections:
            return 30  # fallback

        score = self.BASE_SCORE

        present_classes = {}

        # Keep max confidence per class
        for cls_id, conf in detections:
            cls_name = CLASS_NAMES[cls_id]
            present_classes[cls_name] = max(
                present_classes.get(cls_name, 0), conf
            )

        # Apply weights ONCE per class
        for cls_name, conf in present_classes.items():
            if cls_name in SAFETY_WEIGHTS:
                score += SAFETY_WEIGHTS[cls_name] * conf

        return max(0, min(100, int(score)))
