# Dataset Card - Karachi Local Vehicle Detection

Generated: 2026-11-26 22:15:53

## Summary

| Split | Images | Share | Boxes | Boxes/img | Background imgs |
|---|---:|---:|---:|---:|---:|
| train | 970 | 70.0% | 4562 | 4.70 | 0 |
| val | 277 | 20.0% | 1297 | 4.68 | 0 |
| test | 139 | 10.0% | 659 | 4.74 | 0 |
| **total** | **1386** | 100% | **6518** | 4.70 | 0 |

## Instances per class

| Class | train | val | test | total |
|---|---:|---:|---:|---:|
| rickshaw | 1006 | 260 | 142 | 1408 |
| chingchi | 0 | 0 | 0 | 0 |
| suzuki_pickup | 0 | 0 | 0 | 0 |
| loader_truck | 0 | 0 | 0 | 0 |
| bus | 583 | 162 | 89 | 834 |
| motorcycle | 2973 | 875 | 428 | 4276 |

## Sources

| Source | Images | Boxes | Dropped boxes | Mapping |
|---|---:|---:|---:|---|
| idd | 1386 | 6518 | 0 | motorcycle->motorcycle, autorickshaw->rickshaw, bus->bus |

## Composition and provenance

- Compiled by: Abdul Ahad (23K-0883), Moksh Kumar (23K-0893).
- Public/proxy sources are listed above; they are not Karachi footage.
- Annotation protocol: see `docs/ANNOTATION_GUIDE.md`.
- Near-duplicate frames removed: 0.
- Split policy: grouped 70%/20%/10%, dedupe hamming<=6, seed=42.

## Known limitations

- Proxy/public data is not Karachi-specific; it is used only to bootstrap the pipeline.
- Class coverage is uneven (see table above). Classes with <50 training instances
  cannot be expected to reach reliable AP; collect more of them.
- Night, rain and heavy-occlusion scenes are under-represented by construction.

## Ethical use

No faces or number plates are intended to be identifiable in the released data.
Do not use this dataset for surveillance of individuals or for enforcement decisions.
Model outputs are probabilistic and must be human-reviewed.
