# Evaluation - idd_yolo11s

- Weights: `models/idd_yolo11s_best.pt`
- Split: `test` (139 images)
- Baseline (COCO): False
- Conf: 0.25 | IoU: 0.5

| Class | AP@0.5 | AP@0.75 | AP@0.5:0.95 | Precision | Recall | F1 | GT | Pred | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rickshaw | 0.610 | 0.474 | 0.436 | 0.806 | 0.528 | 0.638 | 142 | 93 | 75 | 18 | 67 |
| chingchi | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| suzuki_pickup | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| loader_truck | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| bus | 0.617 | 0.443 | 0.434 | 0.800 | 0.584 | 0.675 | 89 | 65 | 52 | 13 | 37 |
| motorcycle | 0.630 | 0.347 | 0.343 | 0.680 | 0.610 | 0.643 | 428 | 384 | 261 | 123 | 167 |

**Overall:** mAP@0.5 = 0.619, mAP@0.5:0.95 = 0.405, P = 0.716, R = 0.589, F1 = 0.646 (139 images, 659 GT boxes)

