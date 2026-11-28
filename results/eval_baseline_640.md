# Evaluation - baseline_640

- Weights: `yolo11s.pt`
- Split: `test` (139 images)
- Baseline (COCO): True
- Conf: 0.25 | IoU: 0.5

| Class | AP@0.5 | AP@0.75 | AP@0.5:0.95 | Precision | Recall | F1 | GT | Pred | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rickshaw | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 142 | 0 | 0 | 0 | 142 |
| chingchi | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| suzuki_pickup | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| loader_truck | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0 |
| bus | 0.385 | 0.318 | 0.297 | 0.711 | 0.360 | 0.478 | 89 | 45 | 32 | 13 | 57 |
| motorcycle | 0.393 | 0.178 | 0.201 | 0.759 | 0.332 | 0.462 | 428 | 187 | 142 | 45 | 286 |

**Overall:** mAP@0.5 = 0.259, mAP@0.5:0.95 = 0.166, P = 0.279, R = 0.264, F1 = 0.271 (139 images, 659 GT boxes)

