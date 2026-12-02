from ultralytics import YOLO

# Load YOLOv8 Pose Model

model = YOLO('yolov8n-pose.pt')

print('Model loaded successfully!')

print('Model task:', model.task)

results = model.predict(
    source='test.jpg',
    conf=0.5,
    save=True
)
print('Pose detection completed')