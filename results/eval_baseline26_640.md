# Evaluation - baseline26_640

- Weights: `yolo26s.pt`
- Split: `test` (139 images)
- Baseline (COCO): True
- Conf: 0.25 | IoU: 0.5

| Class | AP@0.5 | AP@0.75 | AP@0.5:0.95 | Precision | Recall | F1 | GT | Pred | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rickshaw | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 142 | 0 | 0 | 0 | 142 |
| chingchi | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| suzuki_pickup | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| loader_truck | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| bus | 0.390 | 0.354 | 0.300 | 0.642 | 0.382 | 0.479 | 89 | 53 | 34 | 19 | 55 |
| motorcycle | 0.423 | 0.188 | 0.208 | 0.774 | 0.353 | 0.485 | 428 | 195 | 151 | 44 | 277 |

**Overall:** mAP@0.5 = 0.271, mAP@0.5:0.95 = 0.170, P = 0.282, R = 0.281, F1 = 0.282 (139 images, 659 GT boxes)

