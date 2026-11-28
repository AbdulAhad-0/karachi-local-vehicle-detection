# Error analysis - `yolo11n_khi`
Operating point: conf >= 0.25, IoU >= 0.5. Images: 139. mAP@0.5: 0.349.
## Per-class results
| Class | AP@0.5 | P | R | F1 | GT | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|
| rickshaw | 0.337 | 0.750 | 0.296 | 0.424 | 142 | 42 | 14 | 100 |
| chingchi | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| suzuki_pickup | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| loader_truck | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| bus | 0.374 | 0.618 | 0.382 | 0.472 | 89 | 34 | 21 | 55 |
| motorcycle | 0.335 | 0.677 | 0.294 | 0.410 | 428 | 126 | 60 | 302 |

## Where the model fails

| Condition | Images | GT boxes | Recall |
|---|---|---|---|
| all | 139 | 659 | 0.307 |
| night | 2 | 17 | 0.294 |
| crowded | 28 | 379 | 0.201 |
| small | 58 | 444 | 0.198 |
| occluded | 47 | 443 | 0.251 |

## Confusion between classes (top pairs)

| Count | Ground truth | Predicted as |
|---|---|---|
| 1 | rickshaw | motorcycle |

## Figures

![False positives](reports/galleries/yolo11n_khi/gallery_false_positives.jpg)
*Figure: images with the most false positives. Red = wrong box, dashed yellow = missed ground truth.*

![Missed detections](reports/galleries/yolo11n_khi/gallery_missed.jpg)
*Figure: images with the most missed ground-truth vehicles.*

![Correct detections](reports/galleries/yolo11n_khi/gallery_correct.jpg)
*Figure: strongest correct detections.*

![Confusion matrix](reports/figures/confusion_yolo11n_khi.png)

![PR curve](reports/figures/pr_curve_yolo11n_khi.png)

## Observations to discuss in the report
- Weakest class: **motorcycle** (AP@0.5 = 0.335, 428 GT boxes). Look at its FP/FN gallery before drawing conclusions.
- Night recall 0.294 vs overall 0.307: drop of +0.012.
- Crowded scenes (>=8 vehicles): recall 0.201 vs 0.307 overall.
- Occluded objects (>=30% covered): recall 0.251 vs 0.307.
- Recall on small objects (<32x32 px): 0.198.
- Total errors at this operating point: 95 false positives, 457 misses (69.3% miss rate).

## Manual notes (fill in after reviewing the galleries)
- Rickshaw vs chingchi: ...
- Night scenes: ...
- Occlusion / crowding: ...
- Small distant vehicles: ...
- Label quality issues spotted: ...
