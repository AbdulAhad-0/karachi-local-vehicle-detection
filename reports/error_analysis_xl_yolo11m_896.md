# Error analysis - `xl_yolo11m_896`
Operating point: conf >= 0.25, IoU >= 0.5. Images: 139. mAP@0.5: 0.717.
## Per-class results
| Class | AP@0.5 | P | R | F1 | GT | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|
| rickshaw | 0.707 | 0.585 | 0.655 | 0.618 | 142 | 93 | 66 | 49 |
| chingchi | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| suzuki_pickup | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| loader_truck | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| bus | 0.753 | 0.691 | 0.753 | 0.720 | 89 | 67 | 30 | 22 |
| motorcycle | 0.690 | 0.577 | 0.692 | 0.629 | 428 | 296 | 217 | 132 |

## Where the model fails

| Condition | Images | GT boxes | Recall |
|---|---|---|---|
| all | 139 | 659 | 0.692 |
| night | 2 | 17 | 0.647 |
| crowded | 28 | 379 | 0.617 |
| small | 58 | 444 | 0.617 |
| occluded | 47 | 443 | 0.659 |

## Confusion between classes (top pairs)

| Count | Ground truth | Predicted as |
|---|---|---|
| 3 | bus | rickshaw |

## Figures

![False positives](reports/galleries/xl_yolo11m_896/gallery_false_positives.jpg)
*Figure: images with the most false positives. Red = wrong box, dashed yellow = missed ground truth.*

![Missed detections](reports/galleries/xl_yolo11m_896/gallery_missed.jpg)
*Figure: images with the most missed ground-truth vehicles.*

![Correct detections](reports/galleries/xl_yolo11m_896/gallery_correct.jpg)
*Figure: strongest correct detections.*

![Confusion matrix](reports/figures/confusion_xl_yolo11m_896.png)

![PR curve](reports/figures/pr_curve_xl_yolo11m_896.png)

## Observations to discuss in the report
- Weakest class: **motorcycle** (AP@0.5 = 0.690, 428 GT boxes). Look at its FP/FN gallery before drawing conclusions.
- Night recall 0.647 vs overall 0.692: drop of +0.045.
- Crowded scenes (>=8 vehicles): recall 0.617 vs 0.692 overall.
- Occluded objects (>=30% covered): recall 0.659 vs 0.692.
- Recall on small objects (<32x32 px): 0.617.
- Total errors at this operating point: 313 false positives, 203 misses (30.8% miss rate).

## Manual notes (fill in after reviewing the galleries)
- Rickshaw vs chingchi: ...
- Night scenes: ...
- Occlusion / crowding: ...
- Small distant vehicles: ...
- Label quality issues spotted: ...
