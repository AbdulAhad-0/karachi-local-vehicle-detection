# Baseline vs fine-tuned: `xl_yolo11l_768` against `baseline_xl`

Test images compared: **139**

## Overall

| Metric | Baseline | Fine-tuned | Delta | Relative |
|---|---:|---:|---:|---:|
| mAP@0.5 | 0.2593 | 0.7424 | +0.4831 | +186.3% |
| mAP@0.5:0.95 | 0.1661 | 0.5108 | +0.3447 | +207.5% |
| Precision | 0.2793 | 0.6272 | +0.3479 | +124.6% |
| Recall | 0.2640 | 0.7071 | +0.4431 | +167.8% |
| F1 | 0.2715 | 0.6648 | +0.3933 | +144.9% |

## Per class (AP@0.5)

| Class | GT boxes | Baseline | Fine-tuned | Delta |
|---|---:|---:|---:|---:|
| rickshaw | 142 | 0.0000 | 0.7055 | +0.7055 |
| chingchi | 0 | n/a | n/a | n/a |
| suzuki_pickup | 0 | n/a | n/a | n/a |
| loader_truck | 0 | n/a | n/a | n/a |
| bus | 89 | 0.3849 | 0.8159 | +0.4310 |
| motorcycle | 428 | 0.3930 | 0.7058 | +0.3128 |

## Does the baseline even see local vehicles?

Class-agnostic coverage = share of GT boxes that receive *any* vehicle box with IoU >= 0.5, regardless of the predicted label.

| Model | GT covered | GT total | Coverage |
|---|---:|---:|---:|
| baseline | 242 | 659 | 0.367 |
| finetuned | 467 | 659 | 0.709 |

## Is the improvement real?

Paired image-level bootstrap (300 resamples, 139 images): mAP@0.5 gain = **+0.4810** (95% CI [+0.4259, +0.5411]), P(gain <= 0) = 0.0033.

The 95% CI excludes zero and is positive: the fine-tuned model is reliably better on this test set.

![Per-class AP comparison](reports/figures/comparison_baseline_xl_xl_yolo11l_768.png)
