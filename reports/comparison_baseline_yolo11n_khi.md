# Baseline vs fine-tuned: `yolo11n_khi` against `baseline`

Test images compared: **139**

## Overall

| Metric | Baseline | Fine-tuned | Delta | Relative |
|---|---:|---:|---:|---:|
| mAP@0.5 | 0.2242 | 0.3488 | +0.1246 | +55.6% |
| mAP@0.5:0.95 | 0.1388 | 0.2288 | +0.0900 | +64.9% |
| Precision | 0.2490 | 0.6801 | +0.4311 | +173.1% |
| Recall | 0.1897 | 0.3065 | +0.1168 | +61.6% |
| F1 | 0.2153 | 0.4226 | +0.2073 | +96.3% |

## Per class (AP@0.5)

| Class | GT boxes | Baseline | Fine-tuned | Delta |
|---|---:|---:|---:|---:|
| rickshaw | 142 | 0.0000 | 0.3374 | +0.3374 |
| chingchi | 0 | n/a | n/a | n/a |
| suzuki_pickup | 0 | n/a | n/a | n/a |
| loader_truck | 0 | n/a | n/a | n/a |
| bus | 89 | 0.3791 | 0.3739 | -0.0051 |
| motorcycle | 428 | 0.2936 | 0.3350 | +0.0414 |

## Does the baseline even see local vehicles?

Class-agnostic coverage = share of GT boxes that receive *any* vehicle box with IoU >= 0.5, regardless of the predicted label.

| Model | GT covered | GT total | Coverage |
|---|---:|---:|---:|
| baseline | 184 | 659 | 0.279 |
| finetuned | 203 | 659 | 0.308 |

## Is the improvement real?

Paired image-level bootstrap (200 resamples, 139 images): mAP@0.5 gain = **+0.1264** (95% CI [+0.0821, +0.1698]), P(gain <= 0) = 0.0050.

The 95% CI excludes zero and is positive: the fine-tuned model is reliably better on this test set.

![Per-class AP comparison](reports/figures/comparison_baseline_yolo11n_khi.png)
