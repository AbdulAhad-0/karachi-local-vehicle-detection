# Baseline vs fine-tuned: `xl_yolo11s_1024` against `combined_yolo26s`

Test images compared: **139**

## Overall

| Metric | Baseline | Fine-tuned | Delta | Relative |
|---|---:|---:|---:|---:|
| mAP@0.5 | 0.6192 | 0.7092 | +0.0900 | +14.5% |
| mAP@0.5:0.95 | 0.4107 | 0.4927 | +0.0820 | +20.0% |
| Precision | 0.6860 | 0.5490 | -0.1370 | -20.0% |
| Recall | 0.5736 | 0.6965 | +0.1229 | +21.4% |
| F1 | 0.6248 | 0.6140 | -0.0107 | -1.7% |

## Per class (AP@0.5)

| Class | GT boxes | Baseline | Fine-tuned | Delta |
|---|---:|---:|---:|---:|
| rickshaw | 142 | 0.5920 | 0.7106 | +0.1185 |
| chingchi | 0 | n/a | n/a | n/a |
| suzuki_pickup | 0 | n/a | n/a | n/a |
| loader_truck | 0 | n/a | n/a | n/a |
| bus | 89 | 0.6594 | 0.7330 | +0.0736 |
| motorcycle | 428 | 0.6063 | 0.6840 | +0.0777 |

## Does the baseline even see local vehicles?

Class-agnostic coverage = share of GT boxes that receive *any* vehicle box with IoU >= 0.5, regardless of the predicted label.

| Model | GT covered | GT total | Coverage |
|---|---:|---:|---:|
| baseline | 380 | 659 | 0.577 |
| finetuned | 462 | 659 | 0.701 |

## Is the improvement real?

Paired image-level bootstrap (300 resamples, 139 images): mAP@0.5 gain = **+0.0877** (95% CI [+0.0553, +0.1229]), P(gain <= 0) = 0.0033.

The 95% CI excludes zero and is positive: the fine-tuned model is reliably better on this test set.

![Per-class AP comparison](reports/figures/comparison_combined_yolo26s_xl_yolo11s_1024.png)
