# Trained models

The weights are too large for the repository and are attached to the GitHub **release** (Releases → Assets):

| File | Description | Size |
|---|---|---|
| `efficientnetb0_olive.keras` | EfficientNet-B0 classifier (selected model) | 20 MB |
| `efficientnetb0_int8.tflite` | EfficientNet-B0, TFLite dynamic-range int8 (deployed on Android) | 5.1 MB |
| `efficientnetb0_fp32.tflite` | EfficientNet-B0, TFLite fp32 | 19 MB |
| `mobilenetv2_olive.keras` | MobileNetV2 classifier | 12 MB |
| `mobilenetv2_int8.tflite` | MobileNetV2, TFLite int8 | 3.3 MB |
| `mobilenetv2_fp32.tflite` | MobileNetV2, TFLite fp32 | 12 MB |
| `yolov8n_best.pt` | YOLOv8n detector | 6.5 MB |
| `yolov8s_best.pt` | YOLOv8s detector (selected on validation) | 22.5 MB |

Classes (index order): 0 Healthy, 1 Anthracnose, 2 Peacock spot, 3 Sooty mould, 4 Verticillium wilt, 5 Olive knot, 6 Black scale.

Detector box classes (YOLO indices): 0 Anthracnose, 1 Black scale, 2 Healthy, 3 Olive knot, 4 Peacock spot, 5 Sooty mould, 6 Verticillium wilt.
