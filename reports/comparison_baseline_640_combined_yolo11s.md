# Baseline vs fine-tuned: `combined_yolo11s` against `baseline_640`

Test images compared: **139**

## Overall

| Metric | Baseline | Fine-tuned | Delta | Relative |
|---|---:|---:|---:|---:|
| mAP@0.5 | 0.2593 | 0.5930 | +0.3337 | +128.7% |
| mAP@0.5:0.95 | 0.1661 | 0.3909 | +0.2248 | +135.4% |
| Precision | 0.2793 | 0.6470 | +0.3677 | +131.6% |
| Recall | 0.2640 | 0.5812 | +0.3171 | +120.1% |
| F1 | 0.2715 | 0.6123 | +0.3409 | +125.6% |

## Per class (AP@0.5)

| Class | GT boxes | Baseline | Fine-tuned | Delta |
|---|---:|---:|---:|---:|
| rickshaw | 142 | 0.0000 | 0.5688 | +0.5688 |
| chingchi | 0 | n/a | n/a | n/a |
| suzuki_pickup | 0 | n/a | n/a | n/a |
| loader_truck | 0 | n/a | n/a | n/a |
| bus | 89 | 0.3849 | 0.6264 | +0.2415 |
| motorcycle | 428 | 0.3930 | 0.5838 | +0.1908 |

## Does the baseline even see local vehicles?

Class-agnostic coverage = share of GT boxes that receive *any* vehicle box with IoU >= 0.5, regardless of the predicted label.

| Model | GT covered | GT total | Coverage |
|---|---:|---:|---:|
| baseline | 242 | 659 | 0.367 |
| finetuned | 387 | 659 | 0.587 |

## Is the improvement real?

Paired image-level bootstrap (300 resamples, 139 images): mAP@0.5 gain = **+0.3310** (95% CI [+0.2763, +0.3882]), P(gain <= 0) = 0.0033.

The 95% CI excludes zero and is positive: the fine-tuned model is reliably better on this test set.

![Per-class AP comparison](reports/figures/comparison_baseline_640_combined_yolo11s.png)
