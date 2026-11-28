# Baseline vs fine-tuned: `combined_yolo26s` against `baseline26_640`

Test images compared: **139**

## Overall

| Metric | Baseline | Fine-tuned | Delta | Relative |
|---|---:|---:|---:|---:|
| mAP@0.5 | 0.2710 | 0.6192 | +0.3482 | +128.5% |
| mAP@0.5:0.95 | 0.1695 | 0.4107 | +0.2412 | +142.2% |
| Precision | 0.2824 | 0.6860 | +0.4036 | +142.9% |
| Recall | 0.2807 | 0.5736 | +0.2929 | +104.3% |
| F1 | 0.2816 | 0.6248 | +0.3432 | +121.9% |

## Per class (AP@0.5)

| Class | GT boxes | Baseline | Fine-tuned | Delta |
|---|---:|---:|---:|---:|
| rickshaw | 142 | 0.0000 | 0.5920 | +0.5920 |
| chingchi | 0 | n/a | n/a | n/a |
| suzuki_pickup | 0 | n/a | n/a | n/a |
| loader_truck | 0 | n/a | n/a | n/a |
| bus | 89 | 0.3902 | 0.6594 | +0.2692 |
| motorcycle | 428 | 0.4229 | 0.6063 | +0.1834 |

## Does the baseline even see local vehicles?

Class-agnostic coverage = share of GT boxes that receive *any* vehicle box with IoU >= 0.5, regardless of the predicted label.

| Model | GT covered | GT total | Coverage |
|---|---:|---:|---:|
| baseline | 259 | 659 | 0.393 |
| finetuned | 380 | 659 | 0.577 |

## Is the improvement real?

Paired image-level bootstrap (300 resamples, 139 images): mAP@0.5 gain = **+0.3541** (95% CI [+0.3011, +0.4107]), P(gain <= 0) = 0.0033.

The 95% CI excludes zero and is positive: the fine-tuned model is reliably better on this test set.

![Per-class AP comparison](reports/figures/comparison_baseline26_640_combined_yolo26s.png)
