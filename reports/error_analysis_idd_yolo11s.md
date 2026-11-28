# Error analysis - `idd_yolo11s`
Operating point: conf >= 0.25, IoU >= 0.5. Images: 139. mAP@0.5: 0.619.
## Per-class results
| Class | AP@0.5 | P | R | F1 | GT | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|
| rickshaw | 0.610 | 0.806 | 0.528 | 0.638 | 142 | 75 | 18 | 67 |
| chingchi | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| suzuki_pickup | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| loader_truck | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| bus | 0.617 | 0.800 | 0.584 | 0.675 | 89 | 52 | 13 | 37 |
| motorcycle | 0.630 | 0.680 | 0.610 | 0.643 | 428 | 261 | 123 | 167 |

## Where the model fails

| Condition | Images | GT boxes | Recall |
|---|---|---|---|
| all | 139 | 659 | 0.589 |
| night | 2 | 17 | 0.647 |
| crowded | 28 | 379 | 0.517 |
| small | 58 | 444 | 0.509 |
| occluded | 47 | 443 | 0.555 |

## Confusion between classes (top pairs)

| Count | Ground truth | Predicted as |
|---|---|---|
| 1 | bus | rickshaw |

## Figures

![False positives](reports/galleries/idd_yolo11s/gallery_false_positives.jpg)
*Figure: images with the most false positives. Red = wrong box, dashed yellow = missed ground truth.*

![Missed detections](reports/galleries/idd_yolo11s/gallery_missed.jpg)
*Figure: images with the most missed ground-truth vehicles.*

![Correct detections](reports/galleries/idd_yolo11s/gallery_correct.jpg)
*Figure: strongest correct detections.*

![Confusion matrix](reports/figures/confusion_idd_yolo11s.png)

![PR curve](reports/figures/pr_curve_idd_yolo11s.png)

## Observations to discuss in the report
- Weakest class: **rickshaw** (AP@0.5 = 0.610, 142 GT boxes). Look at its FP/FN gallery before drawing conclusions.
- Night recall 0.647 vs overall 0.589: drop of -0.058.
- Crowded scenes (>=8 vehicles): recall 0.517 vs 0.589 overall.
- Occluded objects (>=30% covered): recall 0.555 vs 0.589.
- Recall on small objects (<32x32 px): 0.509.
- Total errors at this operating point: 154 false positives, 271 misses (41.1% miss rate).

## Manual notes (fill in after reviewing the galleries)
- Rickshaw vs chingchi: ...
- Night scenes: ...
- Occlusion / crowding: ...
- Small distant vehicles: ...
- Label quality issues spotted: ...
