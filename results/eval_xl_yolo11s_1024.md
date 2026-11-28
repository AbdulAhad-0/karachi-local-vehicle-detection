# Evaluation - xl_yolo11s_1024

- Weights: `models/xl_yolo11s_1024_best.pt`
- Split: `test` (139 images)
- Baseline (COCO): False
- Conf: 0.25 | IoU: 0.5

| Class | AP@0.5 | AP@0.75 | AP@0.5:0.95 | Precision | Recall | F1 | GT | Pred | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rickshaw | 0.711 | 0.538 | 0.512 | 0.565 | 0.676 | 0.615 | 142 | 170 | 96 | 74 | 46 |
| chingchi | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| suzuki_pickup | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| loader_truck | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| bus | 0.733 | 0.657 | 0.571 | 0.620 | 0.697 | 0.656 | 89 | 100 | 62 | 38 | 27 |
| motorcycle | 0.684 | 0.402 | 0.395 | 0.532 | 0.703 | 0.606 | 428 | 566 | 301 | 265 | 127 |

**Overall:** mAP@0.5 = 0.709, mAP@0.5:0.95 = 0.493, P = 0.549, R = 0.697, F1 = 0.614 (139 images, 659 GT boxes)

