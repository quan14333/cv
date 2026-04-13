from ultralytics import YOLO

model = YOLO("runs/detect/yolo11n_train/weights/best.pt")

model.predict(
    source=r"c:\Users\quan\OneDrive\Pictures\testnha.jpg",
    show=True,
    save=True,
    conf=0.5
)