# Error analysis - `xl_yolo26m_768`
Operating point: conf >= 0.25, IoU >= 0.5. Images: 139. mAP@0.5: 0.708.
## Per-class results
| Class | AP@0.5 | P | R | F1 | GT | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|
| rickshaw | 0.706 | 0.627 | 0.676 | 0.651 | 142 | 96 | 57 | 46 |
| chingchi | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| suzuki_pickup | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| loader_truck | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| bus | 0.712 | 0.670 | 0.708 | 0.689 | 89 | 63 | 31 | 26 |
| motorcycle | 0.705 | 0.602 | 0.708 | 0.651 | 428 | 303 | 200 | 125 |

## Where the model fails

| Condition | Images | GT boxes | Recall |
|---|---|---|---|
| all | 139 | 659 | 0.701 |
| night | 2 | 17 | 0.647 |
| crowded | 28 | 379 | 0.625 |
| small | 58 | 444 | 0.622 |
| occluded | 47 | 443 | 0.668 |

## Confusion between classes (top pairs)

| Count | Ground truth | Predicted as |
|---|---|---|
| 1 | bus | rickshaw |

## Figures

![False positives](reports/galleries/xl_yolo26m_768/gallery_false_positives.jpg)
*Figure: images with the most false positives. Red = wrong box, dashed yellow = missed ground truth.*

![Missed detections](reports/galleries/xl_yolo26m_768/gallery_missed.jpg)
*Figure: images with the most missed ground-truth vehicles.*

![Correct detections](reports/galleries/xl_yolo26m_768/gallery_correct.jpg)
*Figure: strongest correct detections.*

![Confusion matrix](reports/figures/confusion_xl_yolo26m_768.png)

![PR curve](reports/figures/pr_curve_xl_yolo26m_768.png)

## Observations to discuss in the report
- Weakest class: **motorcycle** (AP@0.5 = 0.705, 428 GT boxes). Look at its FP/FN gallery before drawing conclusions.
- Night recall 0.647 vs overall 0.701: drop of +0.054.
- Crowded scenes (>=8 vehicles): recall 0.625 vs 0.701 overall.
- Occluded objects (>=30% covered): recall 0.668 vs 0.701.
- Recall on small objects (<32x32 px): 0.622.
- Total errors at this operating point: 288 false positives, 197 misses (29.9% miss rate).

## Manual notes (fill in after reviewing the galleries)
- Rickshaw vs chingchi: ...
- Night scenes: ...
- Occlusion / crowding: ...
- Small distant vehicles: ...
- Label quality issues spotted: ...
