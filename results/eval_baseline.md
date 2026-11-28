# Evaluation - baseline

- Weights: `yolo11n.pt`
- Split: `test` (139 images)
- Baseline (COCO): True
- Conf: 0.25 | IoU: 0.5

| Class | AP@0.5 | AP@0.75 | AP@0.5:0.95 | Precision | Recall | F1 | GT | Pred | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rickshaw | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 142 | 0 | 0 | 0 | 142 |
| chingchi | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| suzuki_pickup | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| loader_truck | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| bus | 0.379 | 0.291 | 0.275 | 0.612 | 0.337 | 0.435 | 89 | 49 | 30 | 19 | 59 |
| motorcycle | 0.294 | 0.121 | 0.141 | 0.779 | 0.222 | 0.345 | 428 | 122 | 95 | 27 | 333 |

**Overall:** mAP@0.5 = 0.224, mAP@0.5:0.95 = 0.139, P = 0.249, R = 0.190, F1 = 0.215 (139 images, 659 GT boxes)

