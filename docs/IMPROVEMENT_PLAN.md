# Improvement Plan — from 0.619 to 0.75+ mAP@0.5

Current best (Experiment B, yolo11s @640, 60 epochs, IDD-only): **mAP@0.5 = 0.619**,
mAP@0.5:0.95 = 0.405, rickshaw AP = 0.610. Baseline COCO: 0.259.

The goal is 0.75–0.80. These are the levers, ordered by expected gain per GPU-hour,
with the honest ceiling noted at the end.

---

## 1. More training data (largest safe gain)

`bootstrap_idd --limit 4000 --out idd_more` streams 4,000 additional IDD images
(no credentials, no 22 GB download). Combined with the existing 1,386 IDD and
2,488 DhakaAI images, training grows from ~2,900 to ~6,500 images.

**Leakage control:** `prepare_dataset --guard-test-leakage` hashes every test
frame and drops any train/val frame within Hamming distance 4 of it. This is
mandatory when adding frames from the same source pool, otherwise near-duplicate
frames inflate the score.

Expected: **+2 to +5 mAP**, the most reliable gain.

## 2. Higher input resolution

Small, distant motorcycles and rickshaws are under-represented at 640 px.
Training and evaluating at 896–1024 px preserves more detail.

Expected: **+3 to +8 mAP** on small objects; costs 2–2.5× compute.

## 3. Larger model

`yolo11s` → `yolo11m` (20M params) or `yolo11l` (25M). A T4 16 GB fits `m` at
896 with batch 4.

Expected: **+3 to +6 mAP**, with diminishing returns beyond `m`.

## 4. Longer schedule

60 → 100 epochs with `patience 20`, cosine LR and `close_mosaic 10` (default).
The 60-epoch run was still improving when it stopped.

Expected: **+1 to +3 mAP**.

## 5. Test-time augmentation (TTA)

`evaluate --tta` runs the detector on flipped/scaled versions and merges boxes.
Costs ~3–4× inference time, which is irrelevant for 139 test images.

Expected: **+1 to +3 mAP**.

## 6. Ensemble (only if needed)

Combine the best `yolo11m` and `yolo26m` checkpoints with weighted box fusion.
Expected: **+1 to +3 mAP**, at the cost of a new evaluator path. Not in E1–E3;
add only if the single models plateau below target.

## 7. What will *not* be done

- **Pseudo-labelling on the test set** — invalid, leaks test data.
- **Training on augmented copies of test images** — invalid.
- **Reporting a lucky seed** — every result keeps its bootstrap CI.
- **Padding the label set with mismatched source categories** — a class is only
  trained when its annotations are visually verified.

---

## Experiments queued on Kaggle

All use the **same pinned 139-image test set** and the same evaluator.

| ID | Model | imgsz | Epochs | Batch | Data | Purpose |
|---|---|---:|---:|---:|---|---|
| E1 | yolo11m | 896 | 100 | 4 | IDD + IDD-more + DhakaAI | capacity + resolution |
| E2 | yolo11s | 1024 | 100 | 4 | same | resolution with a small model |
| E3 | yolo26m | 768 | 100 | 4 | same | newest architecture |

Each kernel: builds data → baseline A on the pinned test → trains → evaluates
with TTA → error analysis → comparison with CI → report → `artifacts_<tag>.zip`.

Kernels run **two at a time** (Kaggle limit); the third is queued automatically.

---

## Failure log (real, kept for the report)

Two runs of E1–E3 failed before producing numbers. Both causes and fixes:

| Failure | Symptom | Cause | Fix |
|---|---|---|---|
| 1 | kernels ERROR after a few minutes | `train` default `cache: disk` tried to cache ~7,000 images at 896/1024 px (~17–22 GB) and filled Kaggle's working disk | pass `--cache none` |
| 2 | `RuntimeError: HTTP Error 429: Too Many Requests` from `datasets-server.huggingface.co` | three kernels downloaded 4,000 IDD images from HuggingFace **at the same time**, so HuggingFace rate-limited us | build the IDD data **once** and mount it as a Kaggle dataset (`dlp-idd-data`); kernels copy it locally and make no HuggingFace calls |

After fix 2 the kernels no longer touch HuggingFace at all, so concurrent runs are safe.

---

## Honest ceiling

`mAP@0.5 = 0.80` on this test set is **possible but not promised**:

- IDD labels are crowdsourced and include many tiny/occluded vehicles that no
  detector can localise reliably; annotation noise caps AP.
- The test set is only 139 images / 659 boxes, so the 95% CI is roughly ±0.05.
- The three missing classes are absent from training, which does not hurt mAP
  directly (they have no GT in this test split) but limits the project's story.

Realistic target: **0.70–0.76**. If E1–E3 land below that, the next step is an
ensemble and more DhakaAI-style street data, not more epochs on the same images.
