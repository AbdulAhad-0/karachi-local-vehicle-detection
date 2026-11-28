# Evaluation - yolo11n_khi

- Weights: `models/yolo11n_khi_best.pt`
- Split: `test` (139 images)
- Baseline (COCO): False
- Conf: 0.25 | IoU: 0.5

| Class | AP@0.5 | AP@0.75 | AP@0.5:0.95 | Precision | Recall | F1 | GT | Pred | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rickshaw | 0.337 | 0.249 | 0.233 | 0.750 | 0.296 | 0.424 | 142 | 56 | 42 | 14 | 100 |
| chingchi | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| suzuki_pickup | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| loader_truck | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| bus | 0.374 | 0.322 | 0.285 | 0.618 | 0.382 | 0.472 | 89 | 55 | 34 | 21 | 55 |
| motorcycle | 0.335 | 0.158 | 0.168 | 0.677 | 0.294 | 0.410 | 428 | 186 | 126 | 60 | 302 |

**Overall:** mAP@0.5 = 0.349, mAP@0.5:0.95 = 0.229, P = 0.680, R = 0.307, F1 = 0.423 (139 images, 659 GT boxes)

