# Evaluation - combined_yolo26s

- Weights: `models/combined_yolo26s_best.pt`
- Split: `test` (139 images)
- Baseline (COCO): False
- Conf: 0.25 | IoU: 0.5

| Class | AP@0.5 | AP@0.75 | AP@0.5:0.95 | Precision | Recall | F1 | GT | Pred | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rickshaw | 0.592 | 0.512 | 0.438 | 0.731 | 0.535 | 0.618 | 142 | 104 | 76 | 28 | 66 |
| chingchi | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| suzuki_pickup | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| loader_truck | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| bus | 0.659 | 0.509 | 0.469 | 0.695 | 0.640 | 0.667 | 89 | 82 | 57 | 25 | 32 |
| motorcycle | 0.606 | 0.313 | 0.325 | 0.671 | 0.572 | 0.618 | 428 | 365 | 245 | 120 | 183 |

**Overall:** mAP@0.5 = 0.619, mAP@0.5:0.95 = 0.411, P = 0.686, R = 0.574, F1 = 0.625 (139 images, 659 GT boxes)

