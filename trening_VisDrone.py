from ultralytics import YOLO

model_a = YOLO("yolov8n.pt")
model_a.train(
    data="VisDrone.yaml",
    epochs=12,
    imgsz=640,
    fraction=0.2,
    seed=42,
    classes=[3, 4, 5, 8],
    single_cls=True,
    close_mosaic=4,
    name="wariant_A_v8n_640"
)

model_b = YOLO("yolo11s.pt")
model_b.train(
    data="VisDrone.yaml",
    epochs=12,
    imgsz=736,
    batch=2,
    workers=0,
    cache=False,
    fraction=0.2,
    seed=42,
    classes=[3, 4, 5, 8],
    single_cls=True,
    close_mosaic=4,
    name="wariant_B_11s_736"
)
