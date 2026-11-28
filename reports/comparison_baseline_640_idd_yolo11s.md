# Baseline vs fine-tuned: `idd_yolo11s` against `baseline_640`

Test images compared: **139**

## Overall

| Metric | Baseline | Fine-tuned | Delta | Relative |
|---|---:|---:|---:|---:|
| mAP@0.5 | 0.2593 | 0.6190 | +0.3597 | +138.7% |
| mAP@0.5:0.95 | 0.1661 | 0.4045 | +0.2384 | +143.5% |
| Precision | 0.2793 | 0.7159 | +0.4366 | +156.3% |
| Recall | 0.2640 | 0.5888 | +0.3247 | +123.0% |
| F1 | 0.2715 | 0.6461 | +0.3747 | +138.0% |

## Per class (AP@0.5)

| Class | GT boxes | Baseline | Fine-tuned | Delta |
|---|---:|---:|---:|---:|
| rickshaw | 142 | 0.0000 | 0.6096 | +0.6096 |
| chingchi | 0 | n/a | n/a | n/a |
| suzuki_pickup | 0 | n/a | n/a | n/a |
| loader_truck | 0 | n/a | n/a | n/a |
| bus | 89 | 0.3849 | 0.6172 | +0.2323 |
| motorcycle | 428 | 0.3930 | 0.6303 | +0.2372 |

## Does the baseline even see local vehicles?

Class-agnostic coverage = share of GT boxes that receive *any* vehicle box with IoU >= 0.5, regardless of the predicted label.

| Model | GT covered | GT total | Coverage |
|---|---:|---:|---:|
| baseline | 242 | 659 | 0.367 |
| finetuned | 389 | 659 | 0.590 |

## Is the improvement real?

Paired image-level bootstrap (300 resamples, 139 images): mAP@0.5 gain = **+0.3614** (95% CI [+0.2982, +0.4233]), P(gain <= 0) = 0.0033.

The 95% CI excludes zero and is positive: the fine-tuned model is reliably better on this test set.

![Per-class AP comparison](reports/figures/comparison_baseline_640_idd_yolo11s.png)
