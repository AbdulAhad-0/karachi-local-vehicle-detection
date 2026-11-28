# Manual Download Checklist

You chose to download the credentialed sources yourself. This is the exact
order that gives the most value per minute. **You do not need to share any
password or API key.**

Put everything under `data/downloads/` (already created). After each download,
tell me the folder name and I will run inspect → mapping → combined build.

---

## Step 1 — Auto-rickshaw dataset — DONE, but rejected

Downloaded and inspected. It turned out to be **product/catalogue imagery**, not
street scenes, so it will **not** be used for training. Evidence:
`reports/inspection/downloads/class_0_0.jpg`. Details:
`docs/DATASET_SOURCES.md` section 3.1.

**Nothing for you to do here.** Move to Step 2.

---

## Step 2 — DhakaAI — DONE (I downloaded and inspected it)

`awsaf49/dhakaai-3-fold-cv-yolo-dataset` (1.5 GB) is downloaded, inspected and
imported: **2,488 images** with mapped classes. Visual decisions are in
`docs/DATASET_SOURCES.md` section 3.2. Cycle rickshaws and the heavy-goods
categories were **dropped** after looking at the contact sheets.

**Nothing for you to do here.**

---

## Step 3 — Optional extra Karachi data (Roboflow, free account)

Roboflow is only needed if you want *more* Karachi-domain images for the
existing classes. Sign in (free), search, and **export as YOLOv8/YOLO11**:

| Search URL | What to check before export |
|---|---|
| <https://universe.roboflow.com/search?q=auto%20rickshaw%20pakistan> | motorised passenger rickshaws |
| <https://universe.roboflow.com/search?q=bus%20pakistan> | buses and minibuses |
| <https://universe.roboflow.com/search?q=motorcycle%20pakistan> | motorcycles and scooters |

Export format: **YOLOv8** (not COCO, not VOC). Save each export to
`data/downloads/roboflow_<name>/` and import with `src.import_yolo`.

The three project classes already have enough public annotations, so this step
is optional and only improves domain similarity.

---

## Step 4 — Tell me

Reply with the list of folders you placed under `data/downloads/`. I will then:

```bash
# per source: inspect visually first
python -m src.inspect_source --src data/downloads/<folder> --limit 300

# import with an explicit, reviewed mapping
python -m src.import_yolo --src data/downloads/<folder> --out <short_name> \
    --origin "<dataset + URL>" --license "<licence>"

# rebuild combined, keeping the same IDD test groups
python -m src.prepare_dataset --name combined --clean \
    --test-groups-from data/processed/karachi-local-vehicles/split_manifest.csv
```

Then experiments A (COCO), B (IDD-only), C (combined) run on the **same test
groups**, which is what makes the comparison fair.

---

## Do NOT download (too large / low value for this project)

| Dataset | Size | Why not now |
|---|---:|---|
| `mansibmursalin/annotated-rickshaw-images-from-bangladesh` | 4.5 GB | only if Steps 1–3 are done and space allows; cycle-rickshaw risk |
| `hasibzunair/rsud20k-bangladesh-road-scene-understanding` | 10.9 GB | segmentation-heavy, low class overlap |
| IDD full 40k-image set | 21 GB | current 1,386-image subset is enough for B |

---

## Space note

Your C: drive had **6.1 GB free** before the CUDA install. PyTorch CUDA needs
about 5 GB temporarily. If installs keep failing, move the project to D:
(28.7 GB free) or free space first. Datasets should also go to D: if C: stays
tight:

```text
D:\dlp_data\downloads\
```

and point `--src` at that path. The project reads any path.
