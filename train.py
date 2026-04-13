from ultralytics import YOLO

model = YOLO("yolo11m.pt")

model.train(
    data="data.yaml",
    epochs=50,
    imgsz=640,
    name="yolo11n_train"
)