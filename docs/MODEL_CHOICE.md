# Why this detector (and why not "the newest")

## Short answer

We are **not** using YOLOv8. The detector in all experiments is **YOLO11s**
(`yolo11s.pt`, Ultralytics 8.4.x). References to "v8" in the repo come from two
unrelated places:

| Where you see "v8" | What it actually is |
|---|---|
| Roboflow export format "YOLOv8" | a **label-file format** (`class cx cy w h`). YOLO11 and YOLO26 read exactly the same format. |
| `yolov8s-world.pt` in `src/autolabel.py` | **YOLO-World**, an open-vocabulary model used only to *propose* pre-labels. It is not the trained detector. |

## Available families in the installed Ultralytics

`ultralytics/cfg/models/` contains: `v3, v5, v6, v8, v9, v10, 11, 12, 26, rt-detr`.
We verified that **YOLO26 weights load and train on this GPU** (`yolo26s.pt`,
one short run completed).

## Why YOLO11s for the main experiments A/B/C

1. **Fair comparison.** A (COCO baseline) and B/C (fine-tuned) must be the *same
   architecture family*. Swapping to a newer model means the baseline must also
   be that newer model, otherwise the measured "gain" mixes architecture and
   fine-tuning.
2. **Hardware.** The local GPU is a Quadro P2000: 4 GB VRAM, **6 SMs**, sm_61.
   Measured: YOLO11s @640 batch 8 ≈ **20 min/epoch** on 970 images. Only `n`/`s`
   sizes are practical; `m/l/x` would not fit or would be far slower.
3. **Maturity and reproducibility.** YOLO11 has stable COCO weights, predictable
   AMP behaviour and the most complete documentation. For a course submission,
   "it reproduces on a T4 in 2 h" matters more than a 1–2 mAP difference.
4. **Budget.** 60 epochs × 3 experiments is already ~6 h on a Kaggle T4. Adding
   more architectures multiplies that.

## What the newer options would change

| Model | Status | Trade-off |
|---|---|---|
| **YOLO26s** | available, tested on this GPU | end-to-end / NMS-free, claimed better small-object AP; newer, slightly heavier; needs its own COCO baseline for a fair A/B/C |
| **YOLO12s** | available | attention-centric, slower on small GPUs, less mature tooling |
| **RT-DETR** | available | transformer detector, a genuinely different family; much slower to train on 4 GB |
| YOLOv8 / v10 | available | older than YOLO11; no reason to go back |

None of these is "wrong". The question is what the experiment is trying to show:
**fine-tuning gain on local classes**, not an architecture leaderboard.

## Decision (confirmed 2026-11-27)

- **Primary A/B/C:** YOLO11s @640, 60 epochs — wired and reproduced.
- **Experiment D (ablation):** YOLO26s @640 with **its own** COCO baseline
  (`baseline26_640`), evaluated on the same pinned test groups. This answers the
  "why not the newest?" question with numbers instead of opinion.
- Never compare YOLO26 fine-tuned against YOLO11 COCO: each model is compared
  only with its own pretrained baseline.

The Kaggle notebook already contains D: `MODEL_D = 'yolo26s.pt'`,
`TAG_D = 'combined_yolo26s'`, plus a second report
(`reports/REPORT_DRAFT_yolo26.md`). Set `RUN_D = False` to skip it.

Local feasibility: YOLO26s @640 batch 4 completed a short run on the 4 GB P2000,
so the ablation is hardware-compatible; the full 60-epoch run is for Kaggle.
