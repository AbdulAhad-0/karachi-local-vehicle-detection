# Error analysis - `xl_yolo11l_768`
Operating point: conf >= 0.25, IoU >= 0.5. Images: 139. mAP@0.5: 0.742.
## Per-class results
| Class | AP@0.5 | P | R | F1 | GT | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|
| rickshaw | 0.706 | 0.660 | 0.669 | 0.664 | 142 | 95 | 49 | 47 |
| chingchi | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| suzuki_pickup | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| loader_truck | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| bus | 0.816 | 0.750 | 0.809 | 0.778 | 89 | 72 | 24 | 17 |
| motorcycle | 0.706 | 0.594 | 0.699 | 0.642 | 428 | 299 | 204 | 129 |

## Where the model fails

| Condition | Images | GT boxes | Recall |
|---|---|---|---|
| all | 139 | 659 | 0.707 |
| night | 2 | 17 | 0.765 |
| crowded | 28 | 379 | 0.617 |
| small | 58 | 444 | 0.637 |
| occluded | 47 | 443 | 0.661 |

## Confusion between classes (top pairs)

| Count | Ground truth | Predicted as |
|---|---|---|
| 1 | bus | rickshaw |

## Figures

![False positives](reports/galleries/xl_yolo11l_768/gallery_false_positives.jpg)
*Figure: images with the most false positives. Red = wrong box, dashed yellow = missed ground truth.*

![Missed detections](reports/galleries/xl_yolo11l_768/gallery_missed.jpg)
*Figure: images with the most missed ground-truth vehicles.*

![Correct detections](reports/galleries/xl_yolo11l_768/gallery_correct.jpg)
*Figure: strongest correct detections.*

![Confusion matrix](reports/figures/confusion_xl_yolo11l_768.png)

![PR curve](reports/figures/pr_curve_xl_yolo11l_768.png)

## Observations to discuss in the report
- Weakest class: **rickshaw** (AP@0.5 = 0.706, 142 GT boxes). Look at its FP/FN gallery before drawing conclusions.
- Night recall 0.765 vs overall 0.707: drop of -0.058.
- Crowded scenes (>=8 vehicles): recall 0.617 vs 0.707 overall.
- Occluded objects (>=30% covered): recall 0.661 vs 0.707.
- Recall on small objects (<32x32 px): 0.637.
- Total errors at this operating point: 277 false positives, 193 misses (29.3% miss rate).

## Manual notes (fill in after reviewing the galleries)
- Rickshaw vs chingchi: ...
- Night scenes: ...
- Occlusion / crowding: ...
- Small distant vehicles: ...
- Label quality issues spotted: ...
