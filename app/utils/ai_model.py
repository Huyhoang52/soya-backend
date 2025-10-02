from ultralytics import YOLO
from PIL import Image
import torch

# Load YOLO skin detection model
yolo_model = YOLO("yolov8n.pt")

# Load classifier model (PyTorch example)
classifier_model = torch.load("skin_classifier.pt")
classifier_model.eval()

def is_skin(image_path: str) -> bool:
    results = yolo_model(image_path)
    # kiểm tra object class "skin" có detect không
    for r in results:
        if len(r.boxes) > 0:
            return True
    return False

def classify_skin(image_path: str):
    img = Image.open(image_path).convert("RGB")
    # chuyển ảnh sang tensor, resize,... tùy model của bạn
    tensor = torch.tensor(img).unsqueeze(0)
    with torch.no_grad():
        outputs = classifier_model(tensor)
        # giả sử outputs trả logits, apply softmax
        probs = torch.softmax(outputs, dim=1)
        conf, idx = torch.max(probs, 1)
        disease = ["eczema", "psoriasis", "acne"][idx.item()]
        severity = ["mild", "moderate", "severe"][idx.item() % 3]  # ví dụ
    return {"disease": disease, "severity": severity, "confidence": float(conf)}
