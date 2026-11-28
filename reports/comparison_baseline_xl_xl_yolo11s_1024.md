# Baseline vs fine-tuned: `xl_yolo11s_1024` against `baseline_xl`

Test images compared: **139**

## Overall

| Metric | Baseline | Fine-tuned | Delta | Relative |
|---|---:|---:|---:|---:|
| mAP@0.5 | 0.2593 | 0.7092 | +0.4499 | +173.5% |
| mAP@0.5:0.95 | 0.1661 | 0.4927 | +0.3266 | +196.6% |
| Precision | 0.2793 | 0.5490 | +0.2697 | +96.6% |
| Recall | 0.2640 | 0.6965 | +0.4325 | +163.8% |
| F1 | 0.2715 | 0.6140 | +0.3426 | +126.2% |

## Per class (AP@0.5)

| Class | GT boxes | Baseline | Fine-tuned | Delta |
|---|---:|---:|---:|---:|
| rickshaw | 142 | 0.0000 | 0.7106 | +0.7106 |
| chingchi | 0 | n/a | n/a | n/a |
| suzuki_pickup | 0 | n/a | n/a | n/a |
| loader_truck | 0 | n/a | n/a | n/a |
| bus | 89 | 0.3849 | 0.7330 | +0.3481 |
| motorcycle | 428 | 0.3930 | 0.6840 | +0.2910 |

## Does the baseline even see local vehicles?

Class-agnostic coverage = share of GT boxes that receive *any* vehicle box with IoU >= 0.5, regardless of the predicted label.

| Model | GT covered | GT total | Coverage |
|---|---:|---:|---:|
| baseline | 242 | 659 | 0.367 |
| finetuned | 462 | 659 | 0.701 |

## Is the improvement real?

Paired image-level bootstrap (300 resamples, 139 images): mAP@0.5 gain = **+0.4491** (95% CI [+0.4021, +0.5019]), P(gain <= 0) = 0.0033.

The 95% CI excludes zero and is positive: the fine-tuned model is reliably better on this test set.

![Per-class AP comparison](reports/figures/comparison_baseline_xl_xl_yolo11s_1024.png)
