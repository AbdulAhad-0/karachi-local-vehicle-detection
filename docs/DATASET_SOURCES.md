# Dataset Sources, Class Mapping and Access Status

Last searched: 2026-11-26. This file records **what exists, what is usable, and
what was rejected**, so no class is ever mapped by name alone.

---

## 1. How sources were found

- HuggingFace datasets API + full-text search (terms: `rickshaw`, `auto-rickshaw`,
  `tuk tuk`, `chingchi`, `dhaka`, `indian traffic`, `vehicle detection pakistan`,
  `roboflow`, `three wheeler`, `truck detection india`, `pickup truck detection`).
- Kaggle dataset search API (metadata is public; **files require login**).
- Roboflow Universe search (requires a free API key; not queried from this machine).

Result: **exactly one credential-free source with bounding boxes exists for these
classes — IDD.** Everything else that is real needs a Kaggle or Roboflow login.

---

## 2. Credential-free sources (already downloaded)

### 2.1 IDD — India Driving Dataset (detection subset)

| Field | Value |
|---|---|
| Source class names | `autorickshaw`, `motorcycle`, `bus`, `truck`, `car`, `person`, `rider`, `traffic sign`, `vehicle fallback` |
| Download | `python -m src.bootstrap_idd --limit 1400` |
| Mirror | <https://huggingface.co/datasets/izzako/IDD_Detection_CPPE5> |
| Original | <https://idd.insaan.iiit.ac.in> |
| Licence | Research use, IDD terms of use |
| Citation | Varma et al., *IDD: A Dataset for Exploring Problems of Autonomous Navigation in Unconstrained Environments*, WACV 2019 |
| Images downloaded | 1,386 |
| Instances (this build) | rickshaw 1,408 · bus 834 · motorcycle 4,276 |

**Visual verification (done):** `reports/inspection/idd/class_0_rickshaw.jpg`
shows IDD `autorickshaw` is the **motorised yellow/green three-wheeler**, i.e. the
Karachi auto-rickshaw. Mapping `autorickshaw → rickshaw` is therefore valid.
`truck` is a lorry, **not** a Karachi loader/tractor-trolley, so it is **not**
mapped to `loader_truck`.

Status: **usable** for `rickshaw`, `bus`, `motorcycle`.

---

## 3. Sources that need your login (manual download)

These are listed in priority order. Commands assume the Kaggle CLI
(`pip install kaggle`, token at `~/.kaggle/kaggle.json`).

| # | Dataset | Size | Licence | Why it matters | Command |
|---|---|---:|---|---|---|
| 1 | `uzairahmad1434/auto-rickshaw-detection` | 23 MB | Apache-2.0 | 663 images, 1 class, **YOLO format already**, Pakistani author | **downloaded + inspected: REJECTED for training** (see 3.1) |
| 2 | `awsaf49/dhakaai-3-fold-cv-yolo-dataset` | 1.5 GB | GPL-2.0 | Dhaka traffic in **YOLO format**; adds South Asian domain | **downloaded + imported** (2,488 images; see 3.2) |
| 3 | `rifat963/dhakaai-dhaka-based-traffic-detection-dataset` | 1.5 GB | GPL-2.0 | Same challenge, XML annotations; inspect class names | `kaggle datasets download -d rifat963/dhakaai-dhaka-based-traffic-detection-dataset -p data/downloads --unzip` |
| 4 | `tanzimmostafa14/dhaka-occluded-objects-dataset` | 1.3 GB | CC BY-SA 4.0 | Occlusion-focused; useful for error analysis if classes match | `kaggle datasets download -d tanzimmostafa14/dhaka-occluded-objects-dataset -p data/downloads --unzip` |
| 5 | `mansibmursalin/annotated-rickshaw-images-from-bangladesh` | 4.5 GB | CC0 | Thousands of rickshaw images + annotations; **verify cycle vs motorised** | `kaggle datasets download -d mansibmursalin/annotated-rickshaw-images-from-bangladesh -p data/downloads --unzip` |
| 6 | `hasibzunair/rsud20k-bangladesh-road-scene-understanding` | 10.9 GB | CC BY-NC 4.0 | Road-scene segmentation; large, likely not worth it for this project | *(ask before downloading)* |

### 3.1 Inspection result — auto-rickshaw dataset (downloaded 2026-11-26)

Command used:
`kaggle datasets download -d uzairahmad1434/auto-rickshaw-detection -p D:\dlp_data\downloads --unzip`

Facts from `src.inspect_source`:

- 663 images, **808 boxes**, 1 class whose declared name is literally `"0"` (not `auto_rickshaw`).
- Contact sheet: `reports/inspection/downloads/class_0_0.jpg`.

**Verdict: REJECTED as training data.** The contact sheet shows mostly
**product/catalogue photography and renders** of e-rickshaws (clean studio
backgrounds, isolated vehicles, one driver portrait), plus a few Indian street
shots. It is not a traffic-scene dataset. Training on it would push the model
toward clean, isolated rickshaws and away from crowded roads — the opposite of
what we need. The class name `"0"` is also a labelling defect.

It is kept only as an optional out-of-domain sanity set. Not merged into
experiments B or C.

### 3.2 DhakaAI — downloaded, partially used (2,488 images)

Source: `awsaf49/dhakaai-3-fold-cv-yolo-dataset` (Kaggle), GPL-2.0, Dhaka, Bangladesh.
3,498 images, 24,344 boxes, 21 classes.

Visual inspection: `reports/inspection/dhakaai/class_*.jpg`.

| Source class | Instances | Decision | Why |
|---|---:|---|---|
| `three wheelers (CNG)` | 2,989 | **→ rickshaw** | green Bajaj-RE-style **motorised** three-wheeler, same vehicle type as Karachi |
| `bus` | 3,333 | **→ bus** | full-size passenger buses |
| `minibus` | 95 | **→ bus** | passenger minibuses (Hiace/Coaster style) |
| `motorbike` | 2,284 | **→ motorcycle** | motorcycles |
| `scooter` | 38 | **→ motorcycle** | scooters |
| `rickshaw` | 3,536 | **DROP** | **pedal cycle-rickshaw** — not the Karachi motorised rickshaw |
| `pickup` | 1,225 | **DROP** | large flatbed/box **lorries**, not Suzuki Ravi-style small pickups |
| `truck` | 1,492 | **DROP** | lorries/containers, not tractor-trolleys/dumpers |
| `auto rickshaw` | 372 | **DROP** | visually noisy (some boxes are cycle rickshaws); not worth the risk |
| others | — | **DROP** | car, suv, van, minivan, human hauler, taxi, ambulance, army, police, bicycle, wheelbarrow, garbagevan |

Import command (reproducible):
```bash
python -m src.import_yolo --src D:\dlp_data\downloads\dhakaai\dhakaai --out dhakaai \
  --origin "DhakaAI 3-fold YOLO (Kaggle awsaf49), Dhaka, Bangladesh" \
  --license "GPL-2.0" --mapping configs/mapping_dhakaai.json \
  --group-regex "^(?P<group>[a-z0-9]+__[A-Za-z]+)" --require-mapped
```
Result: **2,488 images** kept, 1,010 skipped because they contained no mapped class.

### Roboflow Universe (free account → API key)

Search these and export as **YOLOv8/YOLO11**:

- <https://universe.roboflow.com/search?q=auto%20rickshaw>
- <https://universe.roboflow.com/search?q=rikshaw%20pakistan>
- <https://universe.roboflow.com/search?q=chingchi>
- <https://universe.roboflow.com/search?q=loader%20rickshaw>
- <https://universe.roboflow.com/search?q=suzuki%20pickup>
- <https://universe.roboflow.com/search?q=loader%20truck%20pakistan>

These are the only realistic public sources for **chingchi**, **Suzuki pickup**
and **loader truck**. Nothing credential-free was found for them.

### Not usable (checked, rejected)

| Source | Why rejected |
|---|---|
| HF `shravya11/tuk-tuk-detection` | Exported as **image classification folders**; the original COCO boxes were not preserved. 1,366 images but **zero bounding boxes**. |
| HF `origindatalab/bangladesh-rickshaw-traffic-*` | v1 is video clips (no boxes); v2 has 9 placeholder images. |
| HF `z81980440/vault_dhaka_det_cvat` | Encrypted archives; no usable images. |
| HF `hamimmahmud0/dhaka-traffic-cctv` | Gated (manual approval), encrypted video. |

---

## 4. Class mapping table

Our six classes. `bus` is the internal name for **bus/coach** (the config's
display name is "Bus / Coach"; do not rename the id or existing labels break).

| Our class | Source | Source class | Instances | Status |
|---|---|---|---:|---|
| `rickshaw` | IDD | `autorickshaw` | 1,408 | **sufficient** |
| `rickshaw` | DhakaAI | `three wheelers (CNG)` | 2,989 | **sufficient** |
| `chingchi` | — | — | **0** | **INSUFFICIENT** |
| `suzuki_pickup` | — | — | **0** | **INSUFFICIENT** |
| `loader_truck` | — | — | **0** | **INSUFFICIENT** |
| `bus` | IDD | `bus` | 834 | **sufficient** |
| `bus` | DhakaAI | `bus` + `minibus` | 3,428 | **sufficient** |
| `motorcycle` | IDD | `motorcycle` | 4,276 | **sufficient** |
| `motorcycle` | DhakaAI | `motorbike` + `scooter` | 2,322 | **sufficient** |

Rule from the task: fewer than **100 instances = insufficient**. Three classes
are below that with public credential-free data.

### Why these mappings are *not* made

| Tempting mapping | Verdict | Reason |
|---|---|---|
| Dhaka `rickshaw` → our `rickshaw` | **NO, unless visually confirmed** | In Bangladesh `rickshaw` normally means the **pedal cycle-rickshaw**. Karachi's rickshaw is motorised. Mapping them would poison the class. |
| IDD `truck` → `loader_truck` | **NO** | IDD trucks are lorries; Karachi loaders are tractor-trolleys/dumpers. Different silhouette and use. |
| Any `van` → `suzuki_pickup` | **NO** | Closed-body vans are not flatbed pickups. |
| `minibus` → `bus` | Only after visual check | Acceptable if it is genuinely a passenger minibus (Hiace style), not a goods van. |
| `bicycle` → `motorcycle` | **NO** | Different class, different motion. |

---

## 5. What happens with a manual download

```bash
# 1. inspect BEFORE trusting the names
python -m src.inspect_source --src data/downloads/<dataset> --limit 300

#    -> reports/inspection/<dataset>/summary.md
#    -> one contact sheet per source class; open them and confirm the vehicles

# 2. create the source with an explicit mapping (edit after reading the sheets)
python -m src.import_yolo --src data/downloads/<dataset> --out khi_extra \
    --origin "<dataset name + URL>" --license "<licence>"

#    import_yolo prints any class it could not map. Put the manual mapping in
#    data/raw/khi_extra/source.yaml, e.g.
#      mapping: {auto rickshaw: rickshaw, rickshaw: null, minibus: bus}

# 3. rebuild the combined dataset with the SAME test groups as the IDD-only run
python -m src.prepare_dataset --name combined --clean \
    --test-groups-from data/processed/karachi-local-vehicles/split_manifest.csv

# 4. experiment C
python -m src.train --data data/processed/combined/data.yaml --tag combined \
    --device 0 --imgsz 640 --batch 8 --epochs 60
```

For an **out-of-domain** test (recommended if you download DhakaAI):

```bash
python -m src.prepare_dataset --name combined_ood --clean \
    --holdout-sources dhakaai
```

That puts every DhakaAI group in the test split and trains only on the rest.
Report it as a **separate OOD number**, not as part of the in-domain A/B/C table.

---

## 6. Honest status of the "combined South Asian dataset"

- Without a Kaggle/Roboflow login, the combined dataset **equals IDD**, so
  experiment C cannot differ from B. This is a hard access limitation, not a
  modelling choice.
- `chingchi`, `suzuki_pickup`, `loader_truck` have **no public credential-free
  box annotations**. They will stay `n/a` in every metric until images are
  downloaded (Roboflow/Kaggle) or collected.
- YOLO-World pre-labels are allowed **only** as a starting point; the exact
  review list is written to `data/raw/<source>/labels_pre/review_list.csv` and
  every box must be human-checked.

---

## 7. Citation block for the report

```
IDD: Varma, G., Subramanian, A., Namboodiri, A., Chandraker, M., Jawahar, C.V.
"IDD: A Dataset for Exploring Problems of Autonomous Navigation in Unconstrained
Environments." WACV 2019. https://idd.insaan.iiit.ac.in

DhakaAI (if used): Dhaka AI Traffic Detection Challenge, 2020.
https://www.kaggle.com/datasets/rifat963/dhakaai-dhaka-based-traffic-detection-dataset

Auto-rickshaw detection (if used): Uzair Ahmad, Kaggle, Apache-2.0, 2025.
https://www.kaggle.com/datasets/uzairahmad1434/auto-rickshaw-detection
```
