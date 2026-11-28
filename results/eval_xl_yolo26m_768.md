# Evaluation - xl_yolo26m_768

- Weights: `models/xl_yolo26m_768_best.pt`
- Split: `test` (139 images)
- Baseline (COCO): False
- Conf: 0.25 | IoU: 0.5

| Class | AP@0.5 | AP@0.75 | AP@0.5:0.95 | Precision | Recall | F1 | GT | Pred | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rickshaw | 0.706 | 0.574 | 0.515 | 0.627 | 0.676 | 0.651 | 142 | 153 | 96 | 57 | 46 |
| chingchi | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| suzuki_pickup | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| loader_truck | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| bus | 0.712 | 0.599 | 0.552 | 0.670 | 0.708 | 0.689 | 89 | 94 | 63 | 31 | 26 |
| motorcycle | 0.705 | 0.398 | 0.405 | 0.602 | 0.708 | 0.651 | 428 | 503 | 303 | 200 | 125 |

**Overall:** mAP@0.5 = 0.708, mAP@0.5:0.95 = 0.491, P = 0.616, R = 0.701, F1 = 0.656 (139 images, 659 GT boxes)

