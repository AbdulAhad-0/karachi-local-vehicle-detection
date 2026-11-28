# Dataset Card - Karachi Local Vehicle Detection

Generated: 2026-11-27 19:58:09

## Summary

| Split | Images | Share | Boxes | Boxes/img | Background imgs |
|---|---:|---:|---:|---:|---:|
| train | 4909 | 76.1% | 19644 | 4.00 | 0 |
| val | 1400 | 21.7% | 6860 | 4.90 | 0 |
| test | 139 | 2.2% | 659 | 4.74 | 0 |
| **total** | **6448** | 100% | **27163** | 4.21 | 0 |

## Instances per class

| Class | train | val | test | total |
|---|---:|---:|---:|---:|
| rickshaw | 5147 | 1506 | 142 | 6795 |
| chingchi | 0 | 0 | 0 | 0 |
| suzuki_pickup | 0 | 0 | 0 | 0 |
| loader_truck | 0 | 0 | 0 | 0 |
| bus | 4596 | 1124 | 89 | 5809 |
| motorcycle | 9901 | 4230 | 428 | 14559 |

## Sources

| Source | Images | Boxes | Dropped boxes | Mapping |
|---|---:|---:|---:|---|
| dhakaai | 2488 | 8739 | 13715 | bus->bus, minibus->bus, motorbike->motorcycle, scooter->motorcycle, three wheelers (CNG)->rickshaw |
| idd | 1386 | 6518 | 0 | motorcycle->motorcycle, autorickshaw->rickshaw, bus->bus |
| idd_more | 1977 | 9258 | 0 | motorcycle->motorcycle, autorickshaw->rickshaw, bus->bus |
| idd_val | 2000 | 9207 | 0 | motorcycle->motorcycle, autorickshaw->rickshaw, bus->bus |

## Composition and provenance

- Compiled by: Abdul Ahad (23K-0883), Moksh Kumar (23K-0893).
- Annotation protocol: see `docs/ANNOTATION_GUIDE.md`.
- Public/proxy sources are listed above; they are not Karachi footage.
- Near-duplicate frames removed: 1386.
- Split policy: grouped 70%/20%/10%, dedupe hamming<=6, seed=42, pinned test groups from data/processed/idd_only/split_manifest.csv.

## Known limitations

- Proxy/public data is not Karachi-specific; it is used only to bootstrap the pipeline.
- Class coverage is uneven (see table above). Classes with <50 training instances
  cannot be expected to reach reliable AP; collect more of them.
- Night, rain and heavy-occlusion scenes are under-represented by construction.

## Ethical use

No faces or number plates are intended to be identifiable in the released data.
Do not use this dataset for surveillance of individuals or for enforcement decisions.
Model outputs are probabilistic and must be human-reviewed.
