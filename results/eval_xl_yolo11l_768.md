# Evaluation - xl_yolo11l_768

- Weights: `models/xl_yolo11l_768_best.pt`
- Split: `test` (139 images)
- Baseline (COCO): False
- Conf: 0.25 | IoU: 0.5

| Class | AP@0.5 | AP@0.75 | AP@0.5:0.95 | Precision | Recall | F1 | GT | Pred | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rickshaw | 0.706 | 0.574 | 0.521 | 0.660 | 0.669 | 0.664 | 142 | 144 | 95 | 49 | 47 |
| chingchi | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| suzuki_pickup | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| loader_truck | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| bus | 0.816 | 0.629 | 0.589 | 0.750 | 0.809 | 0.778 | 89 | 96 | 72 | 24 | 17 |
| motorcycle | 0.706 | 0.432 | 0.422 | 0.594 | 0.699 | 0.642 | 428 | 503 | 299 | 204 | 129 |

**Overall:** mAP@0.5 = 0.742, mAP@0.5:0.95 = 0.511, P = 0.627, R = 0.707, F1 = 0.665 (139 images, 659 GT boxes)

