# Experiment log

Fill this in as you run models. The report's results section and the oral
defence both go better when every run has a row here. Keep the tag identical
to the `--tag` you pass to `train` / `evaluate`.

## Runs

| # | Date | Tag | Model | Train data | imgsz | epochs | batch | Time | mAP@0.5 | mAP@0.5:0.95 | Rickshaw AP | Notes |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| P1 | 2026-11-26 | `yolo11n_khi` | yolo11n | IDD | 320 | 10 | 16 | 31 min | 0.349 | 0.229 | 0.337 | preliminary CPU run |
| A | 2026-11-27 | `baseline_640` | yolo11s (COCO) | - | 640 | 0 | - | 10 min | 0.259 | 0.166 | 0.000 | COCO has no rickshaw class |
| B | 2026-11-27 | `idd_yolo11s` | yolo11s | IDD only | 640 | 60 | 16 | 14.5 min | **0.619** | 0.405 | **0.610** | +0.360 mAP vs baseline; CI [0.565, 0.675] |
| C | 2026-11-27 | `combined_yolo11s` | yolo11s | IDD + DhakaAI | 640 | 60 | 16 | 42.7 min | 0.593 | 0.391 | 0.569 | slightly below B: domain shift from DhakaAI |
| D | 2026-11-27 | `combined_yolo26s` | yolo26s | IDD + DhakaAI | 640 | 60 | 16 | 53.6 min | **0.619** | 0.411 | 0.592 | best so far; own baseline `baseline26_640` = 0.271 |
| E1 | 2026-11-27 | `xl_yolo11m_896` | yolo11m | IDD + IDD-more + DhakaAI | 896 | 100 | 4 | 421.5 min | **0.717** | **0.497** | **0.707** | TTA on; best raw mAP; vs E2 +0.008, CI [-0.013,+0.029] -> tied |
| E2 | 2026-11-27 | `xl_yolo11s_1024` | yolo11s | IDD + IDD-more + DhakaAI | 1024 | 80 | 4 | 194 min | 0.709 | 0.493 | 0.711 | TTA on; 3.2h; efficient alternative |
| E3 | 2026-11-28 | `xl_yolo26m_768` | yolo26m | IDD + IDD-more + DhakaAI | 768 | 60 | 4 | 229 min | 0.708 | 0.491 | 0.706 | TTA; best epoch 50 |
| E4 | 2026-11-28 | `xl_yolo11l_768` | yolo11l | + IDD-val (2,000) = ~5,500 | 768 | 70 | 4 | 343 min | **0.742** | **0.511** | 0.706 | TTA; **best single model**; best epoch 60 |
| OOD | | `combined_ood` | yolo11s | combined minus held-out source | 640 | 60 | 8 | | | | | report separately |

All of A, B, C must be evaluated on the **same pinned test groups**
(`--test-groups-from`) and at the **same imgsz**, otherwise the comparison is invalid.

## What to vary (one at a time)

1. **Model size** — `yolo11n` → `yolo11s` → `yolo11m`. Expect +3–8 mAP points at 3–10× training time.
2. **Resolution** — 320 vs 640. Small/distant vehicles benefit most from 640.
3. **Epochs** — 30 vs 80 vs 120 with early stopping. Check `runs/finetune/<tag>/results.csv` for the plateau.
4. **Freeze** — `--freeze 10` for a fast low-LR warm-up on tiny data.
5. **Data** — with vs without the private Karachi split (`--exclude idd`). This is the most important ablation for the report: proxy-only vs proxy+Karachi.

## Reading a run

```
runs/finetune/<tag>/
├─ results.csv          # per-epoch losses + val metrics (plot this)
├─ results.png          # Ultralytics summary plot
├─ confusion_matrix.png # Ultralytics version (class-aware)
├─ weights/best.pt      # copied to models/<tag>_best.pt
└─ args.yaml            # exact hyper-parameters used
```

Our own evaluator (`src.evaluate`) is the one to quote in the report, because it
also scores the COCO baseline on the same footing and emits the per-image data
needed for error analysis.

## Ablation table for the report

| Ablation | Setting A | Setting B | Δ mAP@0.5 | Conclusion |
|---|---|---|---:|---|
| Model size | yolo11n | yolo11s | | |
| Resolution | 320 | 640 | | |
| Data source | IDD only | IDD + Karachi | | |
| Baseline | COCO | fine-tuned | | |

Only claim a conclusion when the paired-bootstrap CI supports it
(`python -m src.compare`).
