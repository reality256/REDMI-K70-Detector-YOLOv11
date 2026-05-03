from ultralytics import YOLO


def main():
    model = YOLO("yolo11n.pt")

    model.train(
        data="dataset/data.yaml",
        epochs=80,
        imgsz=512,
        batch=8,
        patience=20,
        name="redmi_K70_detector",
    )


if __name__ == "__main__":
    main()
