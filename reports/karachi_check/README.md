# Karachi Transport dataset — qualitative domain check

Model: `models/combined_yolo26s_best.pt`  |  imgsz 640  |  conf 0.2

**This dataset has no bounding boxes.** It is a classification dataset
(folders + augmented copies, 224x224). The numbers below are a *weak*
image-level presence check, not mAP, and are not comparable to the
detection results on IDD.

| Folder | Our class | Unique images | Folder class found | Presence |
|---|---|---:|---:|---:|
| Bus | bus | 60 | 44 | 73.3% |
| Bike | motorcycle | 60 | 41 | 68.3% |
| Rickshaw | rickshaw | 60 | 37 | 61.7% |
| Truck | n/a (no equivalent) | 60 | 0 | 0.0% |
| Car | n/a (no equivalent) | 60 | 0 | 0.0% |

## Why the rates are not accuracy

- A hit only means *some box of the expected class exists anywhere in the image*.
- No IoU / localisation is credited, and false positives are not penalised.
- Crops are 224x224, heavily augmented (noise, rotation, colour), and often contain
  several vehicles, so the folder label is not a complete description of the scene.
- `Truck` and `Car` have **no equivalent** in our six-class ontology, so they are
  not scored. Mapping a lorry to `loader_truck` would be wrong.

## What this supports

A qualitative claim only: the model, trained on South Asian proxy data, produces
plausible rickshaw / bus / motorcycle boxes on real Karachi scenes.
It does **not** justify a Karachi mAP or an accuracy claim.

Contact sheets with detections: `reports/karachi_check/<Folder>_detections.jpg`.
