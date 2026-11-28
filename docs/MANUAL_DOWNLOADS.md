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
`docs/DATASET_SOURCES.md` section 3.2. Cycle rickshaws, lorry pickups and lorry
trucks were **dropped** after looking at the contact sheets.

**Nothing for you to do here.** Move to Step 3 (the three missing classes).

---

## Step 3 — The three missing classes (Roboflow, free account)

Only these searches can realistically fill `chingchi`, `suzuki_pickup`,
`loader_truck`. Sign in to Roboflow (free), search, and **export as
YOLOv8/YOLO11**:

| Class | Search URL | What to check before export |
|---|---|---|
| `chingchi` | <https://universe.roboflow.com/search?q=chingchi> | 3-wheeler with an **open cargo bed**, not a passenger rickshaw |
| `suzuki_pickup` | <https://universe.roboflow.com/search?q=suzuki%20pickup> | small flatbed (Ravi/Bolan), not a full-size truck |
| `loader_truck` | <https://universe.roboflow.com/search?q=loader%20truck%20pakistan> | tractor-trolley / dumper, not a lorry |
| fallback | <https://universe.roboflow.com/search?q=auto%20rickshaw%20pakistan> | Pakistani auto-rickshaw scenes |

Export format: **YOLOv8** (not COCO, not VOC). Save each export to
`data/downloads/roboflow_<class>/`.

- [ ] chingchi export
- [ ] suzuki pickup export
- [ ] loader truck export

If you cannot find at least ~100 instances for a class, say so — we will mark it
**INSUFFICIENT** rather than train a class on 3 boxes.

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
