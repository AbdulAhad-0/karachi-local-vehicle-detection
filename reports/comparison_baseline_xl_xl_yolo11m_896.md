# Baseline vs fine-tuned: `xl_yolo11m_896` against `baseline_xl`

Test images compared: **139**

## Overall

| Metric | Baseline | Fine-tuned | Delta | Relative |
|---|---:|---:|---:|---:|
| mAP@0.5 | 0.2593 | 0.7167 | +0.4574 | +176.4% |
| mAP@0.5:0.95 | 0.1661 | 0.4973 | +0.3312 | +199.4% |
| Precision | 0.2793 | 0.5930 | +0.3137 | +112.3% |
| Recall | 0.2640 | 0.6920 | +0.4279 | +162.1% |
| F1 | 0.2715 | 0.6387 | +0.3672 | +135.3% |

## Per class (AP@0.5)

| Class | GT boxes | Baseline | Fine-tuned | Delta |
|---|---:|---:|---:|---:|
| rickshaw | 142 | 0.0000 | 0.7070 | +0.7070 |
| chingchi | 0 | n/a | n/a | n/a |
| suzuki_pickup | 0 | n/a | n/a | n/a |
| loader_truck | 0 | n/a | n/a | n/a |
| bus | 89 | 0.3849 | 0.7530 | +0.3681 |
| motorcycle | 428 | 0.3930 | 0.6902 | +0.2972 |

## Does the baseline even see local vehicles?

Class-agnostic coverage = share of GT boxes that receive *any* vehicle box with IoU >= 0.5, regardless of the predicted label.

| Model | GT covered | GT total | Coverage |
|---|---:|---:|---:|
| baseline | 242 | 659 | 0.367 |
| finetuned | 458 | 659 | 0.695 |

## Is the improvement real?

Paired image-level bootstrap (300 resamples, 139 images): mAP@0.5 gain = **+0.4571** (95% CI [+0.4047, +0.5128]), P(gain <= 0) = 0.0033.

The 95% CI excludes zero and is positive: the fine-tuned model is reliably better on this test set.

![Per-class AP comparison](reports/figures/comparison_baseline_xl_xl_yolo11m_896.png)
