# Baseline vs fine-tuned: `ensemble_best` against `xl_yolo11l_768`

Test images compared: **139**

## Overall

| Metric | Baseline | Fine-tuned | Delta | Relative |
|---|---:|---:|---:|---:|
| mAP@0.5 | 0.7424 | 0.7518 | +0.0094 | +1.3% |
| mAP@0.5:0.95 | 0.5108 | 0.5161 | +0.0053 | +1.0% |
| Precision | 0.6272 | 0.5295 | -0.0977 | -15.6% |
| Recall | 0.7071 | 0.7633 | +0.0561 | +7.9% |
| F1 | 0.6648 | 0.6252 | -0.0395 | -5.9% |

## Per class (AP@0.5)

| Class | GT boxes | Baseline | Fine-tuned | Delta |
|---|---:|---:|---:|---:|
| rickshaw | 142 | 0.7055 | 0.7545 | +0.0490 |
| chingchi | 0 | n/a | n/a | n/a |
| suzuki_pickup | 0 | n/a | n/a | n/a |
| loader_truck | 0 | n/a | n/a | n/a |
| bus | 89 | 0.8159 | 0.7786 | -0.0372 |
| motorcycle | 428 | 0.7058 | 0.7221 | +0.0163 |

## Does the baseline even see local vehicles?

Class-agnostic coverage = share of GT boxes that receive *any* vehicle box with IoU >= 0.5, regardless of the predicted label.

| Model | GT covered | GT total | Coverage |
|---|---:|---:|---:|
| baseline | 467 | 659 | 0.709 |
| finetuned | 506 | 659 | 0.768 |

## Is the improvement real?

Paired image-level bootstrap (300 resamples, 139 images): mAP@0.5 gain = **+0.0228** (95% CI [-0.0001, +0.0430]), P(gain <= 0) = 0.0299.

The CI includes zero: with this test set the gain is not statistically separated from noise. Collect more test images.

![Per-class AP comparison](reports/figures/comparison_xl_yolo11l_768_ensemble_best.png)
