# Results directory

Machine-readable outputs. Commit these (they are small); the imagery in
`reports/figures` and `reports/galleries` is git-ignored.

| File | Produced by | Contents |
|---|---|---|
| `dataset_stats.json` | `prepare_dataset` | images/boxes per split and class, dedupe count, split policy |
| `train_<tag>.json` | `train` | hyper-parameters, duration, best checkpoint path |
| `eval_<tag>.json` | `evaluate` | mAP, per-class AP/P/R/F1, confusion matrix, error buckets, coverage, CI |
| `eval_<tag>_per_image.json` | `evaluate` | per-image GT + predictions + brightness/occlusion (input to error analysis) |
| `eval_<tag>.md` | `evaluate` | the same table in markdown |
| `comparison_<a>_<b>.json` | `compare` | per-class deltas + paired-bootstrap CI |
| `comparison_<a>_<b>.md` | `compare` | comparison write-up |

## Conventions

- `<tag>` is whatever you pass to `--tag`; the README examples use `baseline` and `yolo11n`.
- All AP values are fractions in [0, 1]; multiply by 100 for percentages.
- `ap50` = AP at IoU 0.50; `ap50_95` = mean AP over IoU 0.50:0.95 (10 thresholds).
- `precision` / `recall` / `f1` are at the operating confidence in the JSON (`conf`, default 0.25).
- `coverage` ignores the predicted label: share of GT boxes that received any box at IoU >= 0.5.
  For the COCO baseline this is the honest "can it see it?" number.
- Classes with no GT in the split have `ap50: null` and are excluded from mAP.

## Re-running

```bash
python -m src.evaluate --weights yolo11n.pt --coco-baseline --tag baseline
python -m src.evaluate --weights models/yolo11n_best.pt --tag yolo11n
python -m src.compare --baseline baseline --finetuned yolo11n
```
