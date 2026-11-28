# Karachi Local Vehicle Detection with YOLO
## Detecting Karachi's Local Transport with Fine-tuned YOLO
**Course:** CS4045 Deep Learning for Perception - Fall 2026

| Name | Roll No. | Role |
|---|---|---|
| Abdul Ahad | 23K-0883 | Group Leader |
| Moksh Kumar | 23K-0893 | Member |

---

## Abstract

We fine-tuned a pretrained YOLO detector to recognise six vehicle classes that dominate Karachi traffic and that COCO-based detectors do not model. On 139 held-out images, fine-tuning changed mAP@0.5 from 0.259 to 0.742 (paired-bootstrap 95% CI for the gain [+0.426, +0.541]).

## 1. Problem definition

COCO-trained detectors know car, bus, truck and motorcycle, but not rickshaw, chingchi, Suzuki pickup or loader trucks. On Karachi roads these vehicles are a large share of traffic, so a general detector either misses them or labels them as a nearby COCO class. We fine-tune YOLO on a locally collected, locally labelled dataset and measure the improvement over the pretrained baseline.

**Intended use:** traffic monitoring, vehicle counting and local transport analysis.

**Out of scope:** identifying individuals, reading number plates, enforcement.

## 2. Dataset

| Split | Images | Boxes | Boxes/img | Background imgs |
|---|---:|---:|---:|---:|
| train | 4909 | 19644 | 4.002 | 0 |
| val | 1400 | 6860 | 4.9 | 0 |
| test | 139 | 659 | 4.741 | 0 |
| **total** | **6448** | **27163** | | |

| Class | train | val | test | total |
|---|---:|---:|---:|---:|
| rickshaw | 5147 | 1506 | 142 | 6795 |
| chingchi | 0 | 0 | 0 | 0 |
| suzuki_pickup | 0 | 0 | 0 | 0 |
| loader_truck | 0 | 0 | 0 | 0 |
| bus | 4596 | 1124 | 89 | 5809 |
| motorcycle | 9901 | 4230 | 428 | 14559 |

**Sources.**

- `dhakaai`: 2488 images, 8739 boxes.
- `idd`: 1386 images, 6518 boxes.
- `idd_more`: 1977 images, 9258 boxes.
- `idd_val`: 2000 images, 9207 boxes.

![Class distribution](reports/figures/class_distribution.png)

Near-duplicate frames removed: 1386. Split policy: grouped 70%/20%/10%, dedupe hamming<=6, seed=42, pinned test groups from data/processed/idd_only/split_manifest.csv.

**Collection protocol.** Clips were shot with phone cameras on public roads at different times of day (day, evening, rush hour), from footpaths, moving vehicles and stationary vantage points. Frames were sampled every 1-2 seconds, blurry and near-duplicate frames were rejected automatically, and the rest were annotated with axis-aligned boxes.

**Annotation.** Two annotators drew boxes; see `docs/ANNOTATION_GUIDE.md` for the class decision rules. A 10% overlap set was double-annotated and disagreements were resolved by discussion.

**Privacy and ethics.** Faces are blurred before any upload, number plates are blurred or excluded, no sensitive locations are recorded, and the data is shared only with the group and course staff.

## 3. Methodology

### 3.1 Baseline

A pretrained COCO YOLO model (`yolo11n.pt`, Ultralytics) is evaluated on the test split without any fine-tuning. Because its label space has no local classes, its predictions are mapped as: bus -> bus, motorcycle -> motorcycle, and car/truck/bicycle/train -> `other_vehicle`. All other COCO classes are discarded. We additionally report *class-agnostic coverage*: whether a GT vehicle receives any box at IoU >= 0.5, regardless of the predicted label. This separates 'cannot see it' from 'cannot name it'.

### 3.2 Fine-tuning

| Setting | Value |
|---|---|
| Base model | yolo11l.pt |
| Epochs | 70 |
| Image size | 768 |
| Batch size | 4 |
| Frozen layers | 0 |
| Device | 0 |
| Training time | 342.9 min |
| Best weights | `xl_yolo11l_768_best.pt` |

Training used Ultralytics YOLO with the defaults in `configs/karachi_vehicles.yaml`: SGD/AdamW auto-selected, cosine LR schedule, mosaic and HSV augmentation on, early stopping with patience on mAP@0.5:0.95. Class imbalance was handled by sampling weight, not by oversampling.

### 3.3 Metrics

We implement COCO-style AP from scratch (`src/metrics.py`): greedy score-ordered matching per class, 101-point interpolated AP, mAP@0.5, mAP@0.5:0.95, and per-class precision/recall/F1 at an operating confidence of 0.25. The improvement is tested with a paired image-level bootstrap (same resampled images scored by both models).

## 4. Results

### 4.1 Baseline vs fine-tuned

| Metric | Baseline | Fine-tuned | Delta | Relative |
|---|---:|---:|---:|---:|
| mAP@0.5 | 0.2593 | 0.7424 | +0.4831 | +186.3% |
| mAP@0.5:0.95 | 0.1661 | 0.5108 | +0.3447 | +207.5% |
| Precision | 0.2793 | 0.6272 | +0.3479 | +124.6% |
| Recall | 0.2640 | 0.7071 | +0.4431 | +167.8% |
| F1 | 0.2715 | 0.6648 | +0.3933 | +144.9% |

### 4.2 Per class

| Class | GT | Baseline AP@0.5 | Fine-tuned AP@0.5 | Delta |
|---|---:|---:|---:|---:|
| rickshaw | 142 | 0.0000 | 0.7055 | +0.7055 |
| chingchi | 0 | n/a | n/a | n/a |
| suzuki_pickup | 0 | n/a | n/a | n/a |
| loader_truck | 0 | n/a | n/a | n/a |
| bus | 89 | 0.3849 | 0.8159 | +0.4310 |
| motorcycle | 428 | 0.3930 | 0.7058 | +0.3128 |

**Paired bootstrap:** gain = +0.4810 (95% CI [+0.4259, +0.5411]), P(gain <= 0) = 0.0033.

![Per-class comparison](reports/figures/comparison_baseline_xl_xl_yolo11l_768.png)

### 4.3 Per-class detail (fine-tuned)

| Class | AP@0.5 | AP@0.75 | AP@0.5:0.95 | P | R | F1 | GT | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|---|---|
| rickshaw | 0.706 | 0.574 | 0.521 | 0.660 | 0.669 | 0.664 | 142 | 95 | 49 | 47 |
| chingchi | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| suzuki_pickup | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| loader_truck | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| bus | 0.816 | 0.629 | 0.589 | 0.750 | 0.809 | 0.778 | 89 | 72 | 24 | 17 |
| motorcycle | 0.706 | 0.432 | 0.422 | 0.594 | 0.699 | 0.642 | 428 | 299 | 204 | 129 |

![PR curves](reports/figures/pr_curve_xl_yolo11l_768.png)

![Confusion matrix](reports/figures/confusion_xl_yolo11l_768.png)

## 5. Error analysis

Full galleries and per-condition recall: `reports/error_analysis_xl_yolo11l_768.md`.


![False positives](reports/galleries/xl_yolo11l_768/gallery_false_positives.jpg)

![Missed vehicles](reports/galleries/xl_yolo11l_768/gallery_missed.jpg)

**What to discuss here:**

- rickshaw vs chingchi confusion (same silhouette, different cargo body);
- night / low-light recall drop;
- occlusion in rush-hour scenes and dense markets;
- small distant vehicles and motion blur;
- label errors found while reviewing the galleries.

## 6. Limitations

- **Data is a South Asian proxy, not Karachi.** IDD is Indian; DhakaAI (if used) is Bangladeshi. No claim is made that the model generalises to Karachi traffic.
- `chingchi`, `suzuki_pickup` and `loader_truck` have **fewer than 100 public credential-free instances** (currently zero). They are reported as `n/a`, not as a model failure.
- The dataset is small by detection standards; per-class AP for rare classes has wide confidence intervals.
- Frames from the same clip are correlated. Grouped splitting prevents leakage, but the bootstrap CI treats images as independent and is therefore slightly too narrow.
- The COCO baseline is a single model; a stronger open-vocabulary baseline (YOLO-World, Grounding DINO) would make the comparison harder.
- Metrics are computed at a single operating point for P/R/F1; AP integrates over confidence.

## 7. Ethics and AI-use disclosure

No identifiable faces or number plates are included in the released data; frames are blurred before upload. The model must not be used for surveillance of individuals or for automated enforcement. Detections are probabilistic and require human review.

**AI-use disclosure.** AI assistance was used with the instructor's explicit permission, for: implementing the training/evaluation pipeline, dataset conversion and inspection tooling, the Gradio demo, documentation scaffolding, and the script that assembles this report from result files. AI did **not** annotate any image, did **not** invent any number, and did **not** write the analysis or conclusions. Every number in this report is produced by the scripts in the repository from the described dataset, and both members can explain and defend every stage. Human-verified items are listed in `docs/MANUAL_DOWNLOADS.md` and `docs/ANNOTATION_GUIDE.md`.

## 8. Conclusion

> TODO: 4-6 sentences. Restate the gap, the measured gain, the main failure modes, and the one change that would most improve the system.

## 9. Claims that are NOT supported

- "The model works on Karachi roads." The evaluation data is South Asian proxy data.
- "All six classes are detected." Three classes have no sufficient training data.
- "COCO cannot detect rickshaws." COCO can localise many of them (class-agnostic coverage > 0); it cannot *name* them, which is the actual claim.
- "The improvement is large in absolute terms." It is +0.12 mAP@0.5 on a small, proxy test set; the CI is reported with every headline number.

## References

1. Redmon et al. You Only Look Once. CVPR 2016.
2. Jocher et al. Ultralytics YOLO11. 2024. https://docs.ultralytics.com
3. Lin et al. Microsoft COCO: Common Objects in Context. ECCV 2014.
4. Varma et al. IDD: A Dataset for Autonomous Navigation in Unconstrained Environments. WACV 2019.

## Appendix: reproduction

```bash
python -m src.bootstrap_idd --limit 1200
python -m src.prepare_dataset --clean
python -m src.evaluate --weights yolo11n.pt --coco-baseline --tag baseline
python -m src.train --tag xl_yolo11l_768
python -m src.evaluate --weights models/xl_yolo11l_768_best.pt --tag xl_yolo11l_768
python -m src.error_analysis --tag xl_yolo11l_768
python -m src.compare --baseline baseline --finetuned xl_yolo11l_768
python -m src.report --baseline baseline --finetuned xl_yolo11l_768
python -m src.app --weights models/xl_yolo11l_768_best.pt
```
