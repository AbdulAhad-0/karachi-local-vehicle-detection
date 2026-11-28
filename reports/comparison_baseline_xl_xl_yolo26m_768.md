# Baseline vs fine-tuned: `xl_yolo26m_768` against `baseline_xl`

Test images compared: **139**

## Overall

| Metric | Baseline | Fine-tuned | Delta | Relative |
|---|---:|---:|---:|---:|
| mAP@0.5 | 0.2593 | 0.7077 | +0.4484 | +172.9% |
| mAP@0.5:0.95 | 0.1661 | 0.4908 | +0.3247 | +195.5% |
| Precision | 0.2793 | 0.6160 | +0.3367 | +120.6% |
| Recall | 0.2640 | 0.7011 | +0.4370 | +165.5% |
| F1 | 0.2715 | 0.6558 | +0.3843 | +141.6% |

## Per class (AP@0.5)

| Class | GT boxes | Baseline | Fine-tuned | Delta |
|---|---:|---:|---:|---:|
| rickshaw | 142 | 0.0000 | 0.7056 | +0.7056 |
| chingchi | 0 | n/a | n/a | n/a |
| suzuki_pickup | 0 | n/a | n/a | n/a |
| loader_truck | 0 | n/a | n/a | n/a |
| bus | 89 | 0.3849 | 0.7120 | +0.3271 |
| motorcycle | 428 | 0.3930 | 0.7055 | +0.3124 |

## Does the baseline even see local vehicles?

Class-agnostic coverage = share of GT boxes that receive *any* vehicle box with IoU >= 0.5, regardless of the predicted label.

| Model | GT covered | GT total | Coverage |
|---|---:|---:|---:|
| baseline | 242 | 659 | 0.367 |
| finetuned | 463 | 659 | 0.703 |

## Is the improvement real?

Paired image-level bootstrap (300 resamples, 139 images): mAP@0.5 gain = **+0.4484** (95% CI [+0.3928, +0.5090]), P(gain <= 0) = 0.0033.

The 95% CI excludes zero and is positive: the fine-tuned model is reliably better on this test set.

![Per-class AP comparison](reports/figures/comparison_baseline_xl_xl_yolo26m_768.png)
