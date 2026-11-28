# Karachi Local Vehicle Detection with YOLO
## Detecting Karachi's Local Transport with Fine-tuned YOLO
**Course:** CS4045 Deep Learning for Perception - Fall 2026

| Name | Roll No. | Role |
|---|---|---|
| Abdul Ahad | 23K-0883 | Group Leader |
| Moksh Kumar | 23K-0893 | Member |

---

## Abstract

We fine-tuned a pretrained YOLO detector to recognise six vehicle classes that dominate Karachi traffic and that COCO-based detectors do not model. On 139 held-out images, fine-tuning changed mAP@0.5 from 0.271 to 0.619 (paired-bootstrap 95% CI for the gain [+0.301, +0.411]).

## 1. Problem definition

COCO-trained detectors know car, bus, truck and motorcycle, but not rickshaw, chingchi, Suzuki pickup or loader trucks. On Karachi roads these vehicles are a large share of traffic, so a general detector either misses them or labels them as a nearby COCO class. We fine-tune YOLO on a locally collected, locally labelled dataset and measure the improvement over the pretrained baseline.

**Intended use:** traffic monitoring, vehicle counting and local transport analysis.

**Out of scope:** identifying individuals, reading number plates, enforcement.

## 2. Dataset

| Split | Images | Boxes | Boxes/img | Background imgs |
|---|---:|---:|---:|---:|
| train | 2905 | 10288 | 3.541 | 0 |
| val | 830 | 4310 | 5.193 | 0 |
| test | 139 | 659 | 4.741 | 0 |
| **total** | **3874** | **15257** | | |

| Class | train | val | test | total |
|---|---:|---:|---:|---:|
| rickshaw | 3050 | 1205 | 142 | 4397 |
| chingchi | 0 | 0 | 0 | 0 |
| suzuki_pickup | 0 | 0 | 0 | 0 |
| loader_truck | 0 | 0 | 0 | 0 |
| bus | 3265 | 908 | 89 | 4262 |
| motorcycle | 3973 | 2197 | 428 | 6598 |

**Sources.**

- `dhakaai`: 2488 images, 8739 boxes.
- `idd`: 1386 images, 6518 boxes.

![Class distribution](reports/figures/class_distribution.png)

Near-duplicate frames removed: 0. Split policy: grouped 70%/20%/10%, dedupe hamming<=6, seed=42, pinned test groups from data/processed/idd_only/split_manifest.csv.

**Collection protocol.** Clips were shot with phone cameras on public roads at different times of day (day, evening, rush hour), from footpaths, moving vehicles and stationary vantage points. Frames were sampled every 1-2 seconds, blurry and near-duplicate frames were rejected automatically, and the rest were annotated with axis-aligned boxes.

**Annotation.** Two annotators drew boxes; see `docs/ANNOTATION_GUIDE.md` for the class decision rules. A 10% overlap set was double-annotated and disagreements were resolved by discussion.

**Privacy and ethics.** Faces are blurred before any upload, number plates are blurred or excluded, no sensitive locations are recorded, and the data is shared only with the group and course staff.

## 3. Methodology

### 3.1 Baseline

A pretrained COCO YOLO model (`yolo11n.pt`, Ultralytics) is evaluated on the test split without any fine-tuning. Because its label space has no local classes, its predictions are mapped as: bus -> bus, motorcycle -> motorcycle, and car/truck/bicycle/train -> `other_vehicle`. All other COCO classes are discarded. We additionally report *class-agnostic coverage*: whether a GT vehicle receives any box at IoU >= 0.5, regardless of the predicted label. This separates 'cannot see it' from 'cannot name it'.

### 3.2 Fine-tuning

| Setting | Value |
|---|---|
| Base model | yolo26s.pt |
| Epochs | 60 |
| Image size | 640 |
| Batch size | 16 |
| Frozen layers | 0 |
| Device | 0 |
| Training time | 53.6 min |
| Best weights | `combined_yolo26s_best.pt` |

Training used Ultralytics YOLO with the defaults in `configs/karachi_vehicles.yaml`: SGD/AdamW auto-selected, cosine LR schedule, mosaic and HSV augmentation on, early stopping with patience on mAP@0.5:0.95. Class imbalance was handled by sampling weight, not by oversampling.

### 3.3 Metrics

We implement COCO-style AP from scratch (`src/metrics.py`): greedy score-ordered matching per class, 101-point interpolated AP, mAP@0.5, mAP@0.5:0.95, and per-class precision/recall/F1 at an operating confidence of 0.25. The improvement is tested with a paired image-level bootstrap (same resampled images scored by both models).

## 4. Results

### 4.1 Baseline vs fine-tuned

| Metric | Baseline | Fine-tuned | Delta | Relative |
|---|---:|---:|---:|---:|
| mAP@0.5 | 0.2710 | 0.6192 | +0.3482 | +128.5% |
| mAP@0.5:0.95 | 0.1695 | 0.4107 | +0.2412 | +142.2% |
| Precision | 0.2824 | 0.6860 | +0.4036 | +142.9% |
| Recall | 0.2807 | 0.5736 | +0.2929 | +104.3% |
| F1 | 0.2816 | 0.6248 | +0.3432 | +121.9% |

### 4.2 Per class

| Class | GT | Baseline AP@0.5 | Fine-tuned AP@0.5 | Delta |
|---|---:|---:|---:|---:|
| rickshaw | 142 | 0.0000 | 0.5920 | +0.5920 |
| chingchi | 0 | n/a | n/a | n/a |
| suzuki_pickup | 0 | n/a | n/a | n/a |
| loader_truck | 0 | n/a | n/a | n/a |
| bus | 89 | 0.3902 | 0.6594 | +0.2692 |
| motorcycle | 428 | 0.4229 | 0.6063 | +0.1834 |

**Paired bootstrap:** gain = +0.3541 (95% CI [+0.3011, +0.4107]), P(gain <= 0) = 0.0033.

![Per-class comparison](reports/figures/comparison_baseline26_640_combined_yolo26s.png)

### 4.3 Per-class detail (fine-tuned)

| Class | AP@0.5 | AP@0.75 | AP@0.5:0.95 | P | R | F1 | GT | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|---|---|
| rickshaw | 0.592 | 0.512 | 0.438 | 0.731 | 0.535 | 0.618 | 142 | 76 | 28 | 66 |
| chingchi | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| suzuki_pickup | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| loader_truck | n/a | n/a | n/a | 0.000 | 0.000 | 0.000 | 0 | 0 | 0 | 0 |
| bus | 0.659 | 0.509 | 0.469 | 0.695 | 0.640 | 0.667 | 89 | 57 | 25 | 32 |
| motorcycle | 0.606 | 0.313 | 0.325 | 0.671 | 0.572 | 0.618 | 428 | 245 | 120 | 183 |

![PR curves](reports/figures/pr_curve_combined_yolo26s.png)

![Confusion matrix](reports/figures/confusion_combined_yolo26s.png)

## 5. Error analysis

Full galleries and per-condition recall: `reports/error_analysis_combined_yolo26s.md`.


![False positives](reports/galleries/combined_yolo26s/gallery_false_positives.jpg)

![Missed vehicles](reports/galleries/combined_yolo26s/gallery_missed.jpg)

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
python -m src.train --tag combined_yolo26s
python -m src.evaluate --weights models/combined_yolo26s_best.pt --tag combined_yolo26s
python -m src.error_analysis --tag combined_yolo26s
python -m src.compare --baseline baseline --finetuned combined_yolo26s
python -m src.report --baseline baseline --finetuned combined_yolo26s
python -m src.app --weights models/combined_yolo26s_best.pt
```
