from ultralytics import YOLO

model = YOLO("runs/detect/redmi_K70_detector-3/weights/best.pt")


def main():
    model.predict(source=0, show=True, conf=0.25)  # 摄像头


if __name__ == "__main__":
    main()
