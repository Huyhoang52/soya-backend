# app/ai/predictor.py
from .yolo_checker import is_skin_image
from .classifier import classify_disease

def predict_image(image_path: str):
    if not is_skin_image(image_path):
        return {"error": "Ảnh không phải da, vui lòng chụp lại."}

    disease, severity, confidence = classify_disease(image_path)

    return {
        "disease": disease,
        "severity": severity,
        "confidence": confidence
    }
