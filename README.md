# Redmi K70 Detector

A YOLO-based single-class object detection project for identifying a specific personal phone, Redmi K70, from images, videos, and real-time webcam streams.

## Overview

This project fine-tunes a YOLO model to detect one specific personal object rather than a general object category. The main challenge is to distinguish my own Redmi K70 from other visually similar phones by using both positive samples and negative samples.

## Features

- Single-class object detection
- Image, video, and webcam inference
- Custom YOLO dataset annotation
- Negative samples for false-positive reduction
- Lightweight model suitable for real-time detection

## Model

- Base model: YOLO11n
- Task: Object Detection
- Input size: 512
- Class: `my_phone`

## Dataset

The dataset contains:
- Positive samples: Redmi K70 under different angles, lighting conditions, distances, and backgrounds
- Negative samples: other phones, desks, books, laptops, and scenes without the target phone

The original dataset is not included due to privacy considerations.

## Project Structure

```text
redmi-k70-detector/
├── config/data.yaml
├── train.py
├── predict.py
├── app.py
├── weights/best.pt
├── assets/
└── README.md