# Data directory

Nothing in here is committed to git except this file. Imagery is large, private,
and must not end up in a public repo.

```
data/
├─ videos/                  # your raw phone clips (mp4/mov) — never shared publicly
├─ raw/                     # unmerged, per-source annotated data
│  └─ <source>/
│     ├─ images/            # jpg/png
│     ├─ labels/            # YOLO .txt, one per image, canonical or source class ids
│     ├─ source.yaml        # provenance + class mapping (required)
│     └─ manifest.csv       # optional, per-image metadata
└─ processed/
   └─ karachi-local-vehicles/
      ├─ images/{train,val,test}/
      ├─ labels/{train,val,test}/
      ├─ data.yaml
      ├─ dataset_stats.json
      ├─ split_manifest.csv
      └─ DATASET_CARD.md
```

## `source.yaml`

Every raw source needs one. Example:

```yaml
name: khi_ahad_01
origin: "Own footage, Shahrah-e-Faisal, Oct 2026"
license: "Own work, course use only"
url: ""
citation: ""
classes: [rickshaw, chingchi, suzuki_pickup, loader_truck, bus, motorcycle]
mapping: {}
label_space: canonical      # or "source" if labels use the order above
group_regex: "^(?P<group>.+?)__f\\d+$"   # frames from one clip share a group
collector: "Abdul Ahad"
location: "Shahrah-e-Faisal"
collected: "2026-10-12"
```

- `label_space: canonical` → label ids already equal the project class order.
- `label_space: source` → label ids index into `classes`; `mapping` translates them.
- `group_regex` is what prevents near-identical frames from leaking across splits.
  Set it so all frames of one video share the same group.

## Sources currently supported

| Source | How to get it | Notes |
|---|---|---|
| `idd` | `python -m src.bootstrap_idd` | public proxy, Indian roads, no credentials |
| `khi_*` | `extract_frames` + annotation + `import_yolo` | your own Karachi footage |
| `synthetic` | `python scripts/smoke_test.py` | pipeline check only, never report on it |

## Do not

- commit `data/raw`, `data/processed` or `data/videos`
- mix proxy (`idd`) and Karachi data in the final reported run — use
  `python -m src.prepare_dataset --clean --exclude idd`
- upload identifiable faces or readable plates anywhere

## Rebuilding

```bash
python -m src.prepare_dataset --clean
```

The build is deterministic: same sources + same seed → same split.
