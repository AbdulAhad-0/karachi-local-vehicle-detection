# Evaluation - combined_yolo11s

- Weights: `models/combined_yolo11s_best.pt`
- Split: `test` (139 images)
- Baseline (COCO): False
- Conf: 0.25 | IoU: 0.5

| Class | AP@0.5 | AP@0.75 | AP@0.5:0.95 | Precision | Recall | F1 | GT | Pred | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rickshaw | 0.569 | 0.452 | 0.413 | 0.694 | 0.542 | 0.609 | 142 | 111 | 77 | 34 | 65 |
| chingchi | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| suzuki_pickup | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| loader_truck | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| bus | 0.626 | 0.486 | 0.454 | 0.688 | 0.596 | 0.639 | 89 | 77 | 53 | 24 | 36 |
| motorcycle | 0.584 | 0.295 | 0.305 | 0.626 | 0.591 | 0.608 | 428 | 404 | 253 | 151 | 175 |

**Overall:** mAP@0.5 = 0.593, mAP@0.5:0.95 = 0.391, P = 0.647, R = 0.581, F1 = 0.612 (139 images, 659 GT boxes)

