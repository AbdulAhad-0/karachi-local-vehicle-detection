# Error analysis - `xl_yolo11s_1024`
Operating point: conf >= 0.25, IoU >= 0.5. Images: 139. mAP@0.5: 0.709.
## Per-class results
| Class | AP@0.5 | P | R | F1 | GT | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|
| rickshaw | 0.711 | 0.565 | 0.676 | 0.615 | 142 | 96 | 74 | 46 |
| chingchi | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| suzuki_pickup | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| loader_truck | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| bus | 0.733 | 0.620 | 0.697 | 0.656 | 89 | 62 | 38 | 27 |
| motorcycle | 0.684 | 0.532 | 0.703 | 0.606 | 428 | 301 | 265 | 127 |

## Where the model fails

| Condition | Images | GT boxes | Recall |
|---|---|---|---|
| all | 139 | 659 | 0.697 |
| night | 2 | 17 | 0.647 |
| crowded | 28 | 379 | 0.617 |
| small | 58 | 444 | 0.617 |
| occluded | 47 | 443 | 0.657 |

## Confusion between classes (top pairs)

| Count | Ground truth | Predicted as |
|---|---|---|
| 3 | bus | rickshaw |

## Figures

![False positives](reports/galleries/xl_yolo11s_1024/gallery_false_positives.jpg)
*Figure: images with the most false positives. Red = wrong box, dashed yellow = missed ground truth.*

![Missed detections](reports/galleries/xl_yolo11s_1024/gallery_missed.jpg)
*Figure: images with the most missed ground-truth vehicles.*

![Correct detections](reports/galleries/xl_yolo11s_1024/gallery_correct.jpg)
*Figure: strongest correct detections.*

![Confusion matrix](reports/figures/confusion_xl_yolo11s_1024.png)

![PR curve](reports/figures/pr_curve_xl_yolo11s_1024.png)

## Observations to discuss in the report
- Weakest class: **motorcycle** (AP@0.5 = 0.684, 428 GT boxes). Look at its FP/FN gallery before drawing conclusions.
- Night recall 0.647 vs overall 0.697: drop of +0.049.
- Crowded scenes (>=8 vehicles): recall 0.617 vs 0.697 overall.
- Occluded objects (>=30% covered): recall 0.657 vs 0.697.
- Recall on small objects (<32x32 px): 0.617.
- Total errors at this operating point: 377 false positives, 200 misses (30.3% miss rate).

## Manual notes (fill in after reviewing the galleries)
- Rickshaw vs chingchi: ...
- Night scenes: ...
- Occlusion / crowding: ...
- Small distant vehicles: ...
- Label quality issues spotted: ...
