# Baseline vs fine-tuned: `xl_yolo11m_896` against `xl_yolo11s_1024`

Test images compared: **139**

## Overall

| Metric | Baseline | Fine-tuned | Delta | Relative |
|---|---:|---:|---:|---:|
| mAP@0.5 | 0.7092 | 0.7167 | +0.0076 | +1.1% |
| mAP@0.5:0.95 | 0.4927 | 0.4973 | +0.0046 | +0.9% |
| Precision | 0.5490 | 0.5930 | +0.0439 | +8.0% |
| Recall | 0.6965 | 0.6920 | -0.0046 | -0.7% |
| F1 | 0.6140 | 0.6387 | +0.0246 | +4.0% |

## Per class (AP@0.5)

| Class | GT boxes | Baseline | Fine-tuned | Delta |
|---|---:|---:|---:|---:|
| rickshaw | 142 | 0.7106 | 0.7070 | -0.0036 |
| chingchi | 0 | n/a | n/a | n/a |
| suzuki_pickup | 0 | n/a | n/a | n/a |
| loader_truck | 0 | n/a | n/a | n/a |
| bus | 89 | 0.7330 | 0.7530 | +0.0201 |
| motorcycle | 428 | 0.6840 | 0.6902 | +0.0062 |

## Does the baseline even see local vehicles?

Class-agnostic coverage = share of GT boxes that receive *any* vehicle box with IoU >= 0.5, regardless of the predicted label.

| Model | GT covered | GT total | Coverage |
|---|---:|---:|---:|
| baseline | 462 | 659 | 0.701 |
| finetuned | 458 | 659 | 0.695 |

## Is the improvement real?

Paired image-level bootstrap (300 resamples, 139 images): mAP@0.5 gain = **+0.0080** (95% CI [-0.0134, +0.0292]), P(gain <= 0) = 0.2226.

The CI includes zero: with this test set the gain is not statistically separated from noise. Collect more test images.

![Per-class AP comparison](reports/figures/comparison_xl_yolo11s_1024_xl_yolo11m_896.png)
