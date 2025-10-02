# app/ai/yolo_checker.py
from ultralytics import YOLO

# Load model YOLO (model giả định, bạn cần train riêng để detect "skin/not skin")
yolo_model = YOLO("yolov8n.pt")  # bạn có thể thay bằng model fine-tuned

def is_skin_image(image_path: str) -> bool:
    results = yolo_model(image_path)
    # Giả sử model detect label "skin" mới hợp lệ
    for r in results:
        for c in r.boxes.cls:
            if int(c) == 0:  # ví dụ class 0 = skin
                return True
    return False
