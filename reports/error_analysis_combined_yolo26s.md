# Error analysis - `combined_yolo26s`
Operating point: conf >= 0.25, IoU >= 0.5. Images: 139. mAP@0.5: 0.619.
## Per-class results
| Class | AP@0.5 | P | R | F1 | GT | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|
| rickshaw | 0.592 | 0.731 | 0.535 | 0.618 | 142 | 76 | 28 | 66 |
| chingchi | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| suzuki_pickup | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| loader_truck | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| bus | 0.659 | 0.695 | 0.640 | 0.667 | 89 | 57 | 25 | 32 |
| motorcycle | 0.606 | 0.671 | 0.572 | 0.618 | 428 | 245 | 120 | 183 |

## Where the model fails

| Condition | Images | GT boxes | Recall |
|---|---|---|---|
| all | 139 | 659 | 0.574 |
| night | 2 | 17 | 0.529 |
| crowded | 28 | 379 | 0.483 |
| small | 58 | 444 | 0.502 |
| occluded | 47 | 443 | 0.519 |

## Confusion between classes (top pairs)

| Count | Ground truth | Predicted as |
|---|---|---|
| 1 | rickshaw | motorcycle |
| 1 | rickshaw | bus |

## Figures

![False positives](reports/galleries/combined_yolo26s/gallery_false_positives.jpg)
*Figure: images with the most false positives. Red = wrong box, dashed yellow = missed ground truth.*

![Missed detections](reports/galleries/combined_yolo26s/gallery_missed.jpg)
*Figure: images with the most missed ground-truth vehicles.*

![Correct detections](reports/galleries/combined_yolo26s/gallery_correct.jpg)
*Figure: strongest correct detections.*

![Confusion matrix](reports/figures/confusion_combined_yolo26s.png)

![PR curve](reports/figures/pr_curve_combined_yolo26s.png)

## Observations to discuss in the report
- Weakest class: **rickshaw** (AP@0.5 = 0.592, 142 GT boxes). Look at its FP/FN gallery before drawing conclusions.
- Night recall 0.529 vs overall 0.574: drop of +0.044.
- Crowded scenes (>=8 vehicles): recall 0.483 vs 0.574 overall.
- Occluded objects (>=30% covered): recall 0.519 vs 0.574.
- Recall on small objects (<32x32 px): 0.502.
- Total errors at this operating point: 173 false positives, 281 misses (42.6% miss rate).

## Manual notes (fill in after reviewing the galleries)
- Rickshaw vs chingchi: ...
- Night scenes: ...
- Occlusion / crowding: ...
- Small distant vehicles: ...
- Label quality issues spotted: ...
