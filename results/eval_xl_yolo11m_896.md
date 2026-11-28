# Evaluation - xl_yolo11m_896

- Weights: `models/xl_yolo11m_896_best.pt`
- Split: `test` (139 images)
- Baseline (COCO): False
- Conf: 0.25 | IoU: 0.5

| Class | AP@0.5 | AP@0.75 | AP@0.5:0.95 | Precision | Recall | F1 | GT | Pred | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rickshaw | 0.707 | 0.534 | 0.500 | 0.585 | 0.655 | 0.618 | 142 | 159 | 93 | 66 | 49 |
| chingchi | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| suzuki_pickup | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| loader_truck | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| bus | 0.753 | 0.665 | 0.592 | 0.691 | 0.753 | 0.720 | 89 | 97 | 67 | 30 | 22 |
| motorcycle | 0.690 | 0.411 | 0.399 | 0.577 | 0.692 | 0.629 | 428 | 513 | 296 | 217 | 132 |

**Overall:** mAP@0.5 = 0.717, mAP@0.5:0.95 = 0.497, P = 0.593, R = 0.692, F1 = 0.639 (139 images, 659 GT boxes)

