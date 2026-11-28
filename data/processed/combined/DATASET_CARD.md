# Dataset Card - Karachi Local Vehicle Detection

Generated: 2026-11-27 00:04:21

## Summary

| Split | Images | Share | Boxes | Boxes/img | Background imgs |
|---|---:|---:|---:|---:|---:|
| train | 2905 | 75.0% | 10288 | 3.54 | 0 |
| val | 830 | 21.4% | 4310 | 5.19 | 0 |
| test | 139 | 3.6% | 659 | 4.74 | 0 |
| **total** | **3874** | 100% | **15257** | 3.94 | 0 |

## Instances per class

| Class | train | val | test | total |
|---|---:|---:|---:|---:|
| rickshaw | 3050 | 1205 | 142 | 4397 |
| chingchi | 0 | 0 | 0 | 0 |
| suzuki_pickup | 0 | 0 | 0 | 0 |
| loader_truck | 0 | 0 | 0 | 0 |
| bus | 3265 | 908 | 89 | 4262 |
| motorcycle | 3973 | 2197 | 428 | 6598 |

## Sources

| Source | Images | Boxes | Dropped boxes | Mapping |
|---|---:|---:|---:|---|
| dhakaai | 2488 | 8739 | 13715 | bus->bus, minibus->bus, motorbike->motorcycle, scooter->motorcycle, three wheelers (CNG)->rickshaw |
| idd | 1386 | 6518 | 0 | motorcycle->motorcycle, autorickshaw->rickshaw, bus->bus |

## Composition and provenance

- Compiled by: Abdul Ahad (23K-0883), Moksh Kumar (23K-0893).
- Annotation protocol: see `docs/ANNOTATION_GUIDE.md`.
- Public/proxy sources are listed above; they are not Karachi footage.
- Near-duplicate frames removed: 0.
- Split policy: grouped 70%/20%/10%, dedupe hamming<=6, seed=42, pinned test groups from data/processed/karachi-local-vehicles/split_manifest.csv.

## Known limitations

- Proxy/public data is not Karachi-specific; it is used only to bootstrap the pipeline.
- Class coverage is uneven (see table above). Classes with <50 training instances
  cannot be expected to reach reliable AP; collect more of them.
- Night, rain and heavy-occlusion scenes are under-represented by construction.

## Ethical use

No faces or number plates are intended to be identifiable in the released data.
Do not use this dataset for surveillance of individuals or for enforcement decisions.
Model outputs are probabilistic and must be human-reviewed.
