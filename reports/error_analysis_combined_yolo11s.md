# Error analysis - `combined_yolo11s`
Operating point: conf >= 0.25, IoU >= 0.5. Images: 139. mAP@0.5: 0.593.
## Per-class results
| Class | AP@0.5 | P | R | F1 | GT | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|
| rickshaw | 0.569 | 0.694 | 0.542 | 0.609 | 142 | 77 | 34 | 65 |
| chingchi | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| suzuki_pickup | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| loader_truck | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| bus | 0.626 | 0.688 | 0.596 | 0.639 | 89 | 53 | 24 | 36 |
| motorcycle | 0.584 | 0.626 | 0.591 | 0.608 | 428 | 253 | 151 | 175 |

## Where the model fails

| Condition | Images | GT boxes | Recall |
|---|---|---|---|
| all | 139 | 659 | 0.581 |
| night | 2 | 17 | 0.588 |
| crowded | 28 | 379 | 0.504 |
| small | 58 | 444 | 0.502 |
| occluded | 47 | 443 | 0.540 |

## Confusion between classes (top pairs)

| Count | Ground truth | Predicted as |
|---|---|---|
| 2 | bus | rickshaw |
| 1 | rickshaw | motorcycle |
| 1 | motorcycle | rickshaw |

## Figures

![False positives](reports/galleries/combined_yolo11s/gallery_false_positives.jpg)
*Figure: images with the most false positives. Red = wrong box, dashed yellow = missed ground truth.*

![Missed detections](reports/galleries/combined_yolo11s/gallery_missed.jpg)
*Figure: images with the most missed ground-truth vehicles.*

![Correct detections](reports/galleries/combined_yolo11s/gallery_correct.jpg)
*Figure: strongest correct detections.*

![Confusion matrix](reports/figures/confusion_combined_yolo11s.png)

![PR curve](reports/figures/pr_curve_combined_yolo11s.png)

## Observations to discuss in the report
- Weakest class: **rickshaw** (AP@0.5 = 0.569, 142 GT boxes). Look at its FP/FN gallery before drawing conclusions.
- Night recall 0.588 vs overall 0.581: drop of -0.007.
- Crowded scenes (>=8 vehicles): recall 0.504 vs 0.581 overall.
- Occluded objects (>=30% covered): recall 0.540 vs 0.581.
- Recall on small objects (<32x32 px): 0.502.
- Total errors at this operating point: 209 false positives, 276 misses (41.9% miss rate).

## Manual notes (fill in after reviewing the galleries)
- Rickshaw vs chingchi: ...
- Night scenes: ...
- Occlusion / crowding: ...
- Small distant vehicles: ...
- Label quality issues spotted: ...
