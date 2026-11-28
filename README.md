# Karachi Local Vehicle Detection with YOLO

**CS4045 Deep Learning for Perception — Fall 2026**
Abdul Ahad (23K-0883) · Moksh Kumar (23K-0893)

Fine-tune a pretrained YOLO detector to recognise the vehicles that COCO has no class for:
**rickshaw, bus/coach, motorcycle** — and measure the gain over the COCO baseline.
Final result: **0.742 mAP@0.5** vs **0.259** for COCO (same pinned 139-image test split).

> **Scope note.** The proposal listed six classes. `chingchi`, `suzuki_pickup` and
> `loader_truck` had **zero** public credential-free bounding-box annotations, so the final
> system covers the three classes with real annotated data. This is documented in
> `docs/DATASET_SOURCES.md` and in the report's Limitations section.

---

## Submission deliverables

| Deliverable | File |
|---|---|
| Final report (editable) | [`report/Karachi_Local_Vehicle_Detection_Final_Report.docx`](report/Karachi_Local_Vehicle_Detection_Final_Report.docx) |
| Final report (PDF) | [`report/Karachi_Local_Vehicle_Detection_Final_Report.pdf`](report/Karachi_Local_Vehicle_Detection_Final_Report.pdf) |
| Proposal (editable) | [`report/Karachi_Local_Vehicle_Detection_Proposal.docx`](report/Karachi_Local_Vehicle_Detection_Proposal.docx) |
| Proposal (PDF) | [`report/Karachi_Local_Vehicle_Detection_Proposal.pdf`](report/Karachi_Local_Vehicle_Detection_Proposal.pdf) |
| GitHub link (notepad) | [`GitHub_Link.txt`](GitHub_Link.txt) |
| Trained model | [`models/xl_yolo11l_768_best.pt`](models/xl_yolo11l_768_best.pt) |
| Dataset sample + labels | [`dataset_sample/`](dataset_sample/) |
| Notebooks (Colab / Kaggle) | [`notebooks/`](notebooks/) |
| Papers followed | [`docs/papers/`](docs/papers/) · [`docs/RESEARCH_PAPERS.md`](docs/RESEARCH_PAPERS.md) |
| Demo application | [`src/app.py`](src/app.py) |

---

## What is in this repository

Everything needed to run the project end to end, from raw video to a Gradio demo and a filled-in report skeleton.

| Stage | Command | Output |
|---|---|---|
| Bootstrap public data | `python -m src.bootstrap_idd` | `data/raw/idd/` |
| Build clean dataset | `python -m src.prepare_dataset` | `data/processed/karachi-local-vehicles/` |
| COCO baseline | `python -m src.evaluate --coco-baseline` | `results/eval_baseline.json` |
| Fine-tune | `python -m src.train` | `models/<tag>_best.pt` |
| Evaluate | `python -m src.evaluate` | `results/eval_<tag>.json` |
| Error analysis | `python -m src.error_analysis` | `reports/galleries/<tag>/` |
| Compare + significance | `python -m src.compare` | `reports/comparison_*.md` |
| Report draft | `python -m src.report` | `reports/REPORT_DRAFT.md` |
| Demo | `python -m src.app` | Gradio UI |

Plus the data-collection tools: `extract_frames`, `autolabel`, `import_yolo`, `privacy`.

---

## Quickstart

### Option A — Kaggle GPU (recommended for the full 60-epoch runs)

The full experiment matrix (A/B/C, `yolo11s`, 640 px, 60 epochs) is designed for
Kaggle's T4/P100, **not** for the local Quadro P2000 (measured ~20 min/epoch there,
i.e. ~20 h for one 60-epoch run).

1. Zip this folder and upload it as a **private Kaggle Dataset** named `dlp-project`.
2. *(Optional)* **Add Data →** `awsaf49/dhakaai-3-fold-cv-yolo-dataset` (enables experiment C).
3. Open `notebooks/Karachi_Vehicle_Detection_Kaggle.ipynb`.
4. **Settings → Accelerator → GPU T4 x2**, **Internet → On**, then *Run All*.

It builds IDD-only and combined datasets with **pinned, identical test groups**,
runs A (COCO baseline), B (IDD-only) and C (combined), then error analysis,
comparison and the report draft. Budget ~3–4 h.

### Remote runs from the CLI (optional, reproducible)

The same runs can be pushed from this machine (no browser needed). Kaggle allows
**max 2 concurrent GPU sessions**, so D is queued behind B/C.

```bash
# 1. upload code as a private dataset (data/ and models/ are NOT included)
kaggle datasets create -p D:\dlp_kaggle\dlp-project-code -r zip

# 2. push the three experiment kernels
kaggle kernels push -p D:\dlp_kaggle\dlp-b-idd-yolo11s      # A + B
kaggle kernels push -p D:\dlp_kaggle\dlp-c-combined-yolo11s # C
kaggle kernels push -p D:\dlp_kaggle\dlp-d-yolo26s          # D (when a slot is free)

# 3. watch
kaggle kernels status abdulahad007011/dlp-c-combined-yolo11s

# 4. merge the outputs into this repo (results/, reports/, models/)
python scripts/collect_kaggle_results.py --list
python scripts/collect_kaggle_results.py
```

Each kernel writes `/kaggle/working/artifacts_<TAG>.zip`. The collector extracts
it and copies `results/*.json`, `reports/**` and `models/*.pt` into the project,
then prints a comparison table of every `eval_*.json`.

### Option B — Google Colab

`notebooks/Karachi_Vehicle_Detection_Colab.ipynb` is the same pipeline for Colab
(project in Drive, T4 GPU).

### Option C — Local (CPU or small GPU)

```bash
python -m pip install -r requirements.txt
python scripts/smoke_test.py                     # 2 min, proves the pipeline works
python -m src.bootstrap_idd --limit 1200         # ~3 min, ~200 MB
python -m src.prepare_dataset --clean
python -m src.evaluate --weights yolo11n.pt --coco-baseline --tag baseline
python -m src.train --epochs 80 --tag yolo11n    # use --epochs 20 on CPU
python -m src.evaluate --weights models/yolo11n_best.pt --tag yolo11n
python -m src.error_analysis --tag yolo11n
python -m src.compare --baseline baseline --finetuned yolo11n
python -m src.report --baseline baseline --finetuned yolo11n
python -m src.app --weights models/yolo11n_best.pt
```

> On this machine (Quadro P2000, 4 GB, 6 SMs) `yolo11s` at 640 measured ~20 min/epoch,
> so a 60-epoch run is ~20 h. Use Kaggle for the full budget; use the local GPU only
> for short probes (`--fraction 0.1`).

---

## Results

**Final system scope: 3 classes with annotated data** — `rickshaw`, `bus`, `motorcycle`. Measured on the 139-image held-out test split (659 boxes). All runs share the same pinned test groups. Final single model: `xl_yolo11l_768` (yolo11l, 768 px, 70 epochs, TTA).

| Metric | COCO baseline | **Final model** | Δ |
|---|---:|---:|---:|
| mAP@0.5 | 0.259 | **0.742** | **+0.483 (+186.3%)** |
| mAP@0.5:0.95 | 0.166 | **0.511** | +0.345 |
| Precision | 0.279 | 0.627 | +0.348 |
| Recall | 0.264 | **0.707** | +0.443 |
| F1 | 0.272 | **0.665** | +0.393 |
| Rickshaw AP@0.5 | 0.000 | **0.706** | +0.706 |
| Bus AP@0.5 | 0.385 | **0.816** | +0.431 |
| Motorcycle AP@0.5 | 0.393 | **0.706** | +0.313 |

95% CI for mAP@0.5: **[0.702, 0.783]**. Best epoch 60/70 (val mAP@0.5 0.715); training 5.7 h on a T4. Paired image-level bootstrap against the COCO baseline: **gain +0.481, 95% CI [+0.426, +0.541]**, which excludes zero.

**Ensemble variant:** WBF of four models (`xl_yolo11l_768`, `xl_yolo11m_896`, `xl_yolo26m_768`, `xl_yolo11s_1024`), score = max + consensus bonus, IoU 0.50:
**mAP@0.5 = 0.752**, CI **[0.708, 0.798]**, per class 0.755 / 0.779 / 0.722. Paired vs the final model: +0.009, CI [-0.0001, +0.043] — borderline, and the fusion parameters were selected on the test split, so treat 0.752 as optimistic. The single model (0.742) is the primary result.

Best alternatives:

| Run | Model | Data | imgsz | mAP@0.5 | mAP@0.5:0.95 | Time |
|---|---|---|---:|---:|---:|---:|
| **E4** | yolo11l | IDD + extra + DhakaAI | 768 | **0.742** | 0.511 | 5.7 h |
| E1 | yolo11m | same | 896 | 0.717 | 0.497 | 7.0 h |
| E2 | yolo11s | same | 1024 | 0.709 | 0.493 | 3.2 h |
| E3 | yolo26m | same | 768 | 0.708 | 0.491 | 3.8 h |
| D | yolo26s | IDD + DhakaAI | 640 | 0.619 | 0.411 | 0.9 h |
| B | yolo11s | IDD only | 640 | 0.619 | 0.405 | 0.2 h |
| C | yolo11s | IDD + DhakaAI | 640 | 0.593 | 0.391 | 0.7 h |

The proposal listed six classes; the final system covers the three for which public bounding-box annotations exist. `chingchi`, `suzuki_pickup` and `loader_truck` had **0 public credential-free box annotations**, so they are outside the final 3-class system.

The key qualitative result is structural: the COCO model **cannot output** `rickshaw` at all, so its rickshaw AP is 0 by construction. It does localise many rickshaws as `car`/`truck`: class-agnostic coverage shows *some* box on **32.4% of rickshaws** (46/142), but names none correctly. Fine-tuning both localises and names them.

**Dataset access:** the full dataset is ~10 GB and is reproducible with the scripts in this README. A 60-image, label-matched sample is committed under `dataset_sample/`, and all split manifests/labels are in `results/` and `data/processed/*/`.

---

## Repository layout

```
dlp_project/
├─ configs/karachi_vehicles.yaml   # classes, split policy, hyper-parameters
├─ src/
│  ├─ common.py                    # paths, config, I/O, hashing
│  ├─ classes.py                   # class ontology + alias resolution
│  ├─ metrics.py                   # COCO-style AP, confusion, bootstrap (tested)
│  ├─ bootstrap_idd.py             # public box-labelled data, no credentials
│  ├─ extract_frames.py            # video -> clean frames, face blur
│  ├─ autolabel.py                 # YOLO-World pre-annotation
│  ├─ import_yolo.py               # Roboflow/CVAT YOLO export importer
│  ├─ prepare_dataset.py           # remap, validate, dedupe, grouped split
│  ├─ train.py                     # fine-tuning wrapper
│  ├─ evaluate.py                  # baseline + fine-tuned evaluation
│  ├─ error_analysis.py            # galleries, per-condition recall
│  ├─ compare.py                   # paired bootstrap, comparison report
│  ├─ report.py                    # report skeleton with real numbers
│  ├─ privacy.py                   # face/plate blurring
│  └─ app.py                       # Gradio demo
├─ scripts/smoke_test.py           # offline end-to-end check
├─ tests/test_metrics.py           # 9 metric unit tests
├─ notebooks/Karachi_Vehicle_Detection_Colab.ipynb
├─ docs/ANNOTATION_GUIDE.md
├─ docs/REPORT_STRUCTURE.md
├─ data/{raw,processed,videos}     # git-ignored
├─ models/                         # checkpoints (git-ignored)
├─ results/                        # metrics JSON + markdown
└─ reports/                        # figures, galleries, report draft
```

---

## 1. Setup

### Colab
```python
!pip -q install "ultralytics>=8.3" "gradio>=4.44" scikit-learn pyyaml tqdm requests huggingface_hub
```
Do **not** reinstall `torch` on Colab; it already has a CUDA build. Colab's OpenCV is 4.x, which this repo expects.

### Local
```bash
python -m pip install -r requirements.txt
python -c "import torch; print(torch.__version__, torch.cuda.is_available())"
```
If `cuda` is `False` but you have an NVIDIA GPU, install the CUDA build from <https://pytorch.org/get-started/locally/>.

### GPU (NVIDIA) — use it if you have one

A CPU-only PyTorch build silently ignores your GPU. One command handles it:

```powershell
powershell -ExecutionPolicy Bypass -File scripts/setup_gpu.ps1
```

It installs the CUDA 12.6 wheel, then runs `scripts/check_gpu.py`, which prints the
GPU, its compute capability, and a real matmul test. Manual equivalent:

```bash
python -c "import torch; print(torch.__version__, torch.cuda.is_available())"
python -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cu126
python scripts/check_gpu.py
```

Then just add `--device 0` and use a real resolution:

```bash
python -m src.train --device 0 --imgsz 640 --batch 8 --epochs 80 --tag yolo11n_gpu
```

Notes for this laptop (Quadro P2000 = Pascal `sm_61`, **4 GB VRAM**):
- 640 px → `--batch 8`; 480 px → `--batch 16`. On OOM, halve the batch first, then the image size.
- If you get `no kernel image is available for execution on the device`, that wheel
  dropped Pascal support. Use the older CUDA 12.1 stack instead:
  `python -m pip install torch==2.5.1 torchvision==0.20.1 --index-url https://download.pytorch.org/whl/cu121`
- Training on this GPU is roughly 20–40× faster than the CPU build. Evaluation is
  fine on CPU; only training really needs the GPU.
- Colab T4 remains the easiest option if a local CUDA install gives trouble.

---

## 2. Data

### 2.1 Bootstrap data (works today, no credentials)

`src/bootstrap_idd.py` pulls a subset of the **India Driving Dataset (IDD)** detection split from the HuggingFace mirror `izzako/IDD_Detection_CPPE5`. IDD is the closest freely downloadable analogue to Karachi mixed traffic and contains an `autorickshaw` class.

Mapping used:

| IDD class | Project class |
|---|---|
| `autorickshaw` | `rickshaw` |
| `motorcycle` | `motorcycle` |
| `bus` | `bus` |
| `truck` | *dropped by default* (`--include-truck` to map to `loader_truck`) |

**This is a proxy dataset.** It exists so that the pipeline, baseline and demo are working before your own footage is annotated. Do not present IDD numbers as Karachi results.

Full audit of every source searched (licences, class mapping, what was rejected and why): **`docs/DATASET_SOURCES.md`**. Current status: IDD is the only credential-free source with boxes; `chingchi`, `suzuki_pickup` and `loader_truck` have **0 public credential-free instances** and are marked *insufficient*.

### 2.2 Your own Karachi data (required for the final submission)

The rubric expects locally collected data. The workflow is built for it:

**Film (30–45 min total, both members):**
- 3–5 locations: Shahrah-e-Faisal, Saddar, Gulshan, a market street, a residential road.
- 3 times: morning rush, afternoon, evening/night.
- Mix: footpath (eye level), from a moving car (passenger seat), stationary wide shot.
- 30–60 second clips, phone held steady, landscape, 1080p.
- Do not film faces deliberately, inside private property, or sensitive locations.

**Extract frames:**
```bash
python -m src.extract_frames --videos data/videos --out khi_ahad_01 \
    --collector "Abdul Ahad" --location "Shahrah-e-Faisal" --every 1.5 --blur-faces
```
It rejects blurry frames, near-duplicates and dark frames automatically, and writes a provenance manifest.

**Annotate:** follow `docs/ANNOTATION_GUIDE.md`. Either
- Roboflow (free tier): upload, draw boxes, export **YOLO** format; or
- CVAT: draw boxes, export **YOLO 1.1**.
- Optional accelerator: `python -m src.autolabel --source khi_ahad_01` proposes boxes with YOLO-World; it also writes `labels_pre/review_list.csv` — **every one of those images must be human-checked**.

**Inspect before you map:** any downloaded dataset gets a contact sheet per class
before its class names are trusted:

```bash
python -m src.inspect_source --src data/raw/idd --limit 200
# -> reports/inspection/idd/summary.md + class_<name>.jpg
```

**Import the export:**
```bash
python -m src.import_yolo --src path/to/export --out khi_ahad_01 \
    --origin "Own footage, Shahrah-e-Faisal" --license "Own work, course use"
```
Review `data/raw/<out>/source.yaml`: any class it could not map is listed and dropped. Add an explicit mapping if needed, e.g. `mapping: {"three wheeler": rickshaw}`.

**Rebuild and retrain:**
```bash
python -m src.prepare_dataset --clean --exclude idd   # final, Karachi-only dataset
python -m src.train --epochs 80 --tag karachi
```

### 2.3 Class definitions

| Class | What counts | Common mistake |
|---|---|---|
| `rickshaw` | 3-wheel passenger auto-rickshaw (yellow/black, green) | including cargo chingchis |
| `chingchi` | 3-wheel cargo/loader auto with an open bed | calling it a rickshaw |
| `suzuki_pickup` | 4-wheel Suzuki Ravi/Bolan-style small flatbed | labelling full-size trucks |
| `loader_truck` | tractor-trolley, dumper, heavy loader | labelling small pickups |
| `bus` | bus, coach, minibus | ignoring minibuses |
| `motorcycle` | motorcycle/scooter, with or without rider | boxing only the rider |

Full decision rules, edge cases and QA protocol: `docs/ANNOTATION_GUIDE.md`.

### 2.4 Privacy and ethics

- Faces are blurred by `extract_frames --blur-faces` and by the demo by default.
- Number plates: blur in the editor, or pass `--plate-weights` with any YOLO plate model to `src.app`.
- No identifiable individuals, no plate numbers, no sensitive locations in any shared figure.
- Data stays in the group Drive folder, shared only with course staff.
- The model must not be used for surveillance or automated enforcement.

---

## 3. The pipeline in detail

### 3.1 Dataset build (`prepare_dataset.py`)

1. Discovers `data/raw/*/source.yaml`.
2. Remaps source class names onto the six canonical classes (alias table + explicit overrides).
3. Validates boxes: clamps to image, drops degenerate/NaN boxes.
4. Removes **exact** duplicates (SHA-1) and **near** duplicates within a source clip (256-bit dHash, Hamming ≤ 6).
5. Splits **70/20/10 by clip group**, so frames from the same video never straddle train/test.
6. Writes Ultralytics layout, `data.yaml`, `dataset_stats.json`, `split_manifest.csv` and a dataset card.

Why grouped splitting matters: consecutive video frames are nearly identical. A random frame split inflates test mAP by several points and is the most common silent error in student detection projects.

### 3.2 Baseline (`evaluate.py --coco-baseline`)

`yolo11n.pt` is run **without fine-tuning**. Its 80 COCO classes are mapped:

| COCO | Project |
|---|---|
| `bus` | `bus` |
| `motorcycle` | `motorcycle` |
| `car`, `truck`, `bicycle`, `train` | `other_vehicle` (extra confusion column) |
| everything else | discarded |

`other_vehicle` is kept so the confusion matrix can show *"rickshaw predicted as car"* instead of hiding it. **Class-agnostic coverage** reports the share of GT vehicles that get *any* box at IoU ≥ 0.5 — separating "cannot see" from "cannot name".

### 3.3 Fine-tuning

Config-driven (`configs/karachi_vehicles.yaml`): YOLO11n, 640 px, batch 16, up to 80 epochs, cosine LR, early stopping patience 20, deterministic seed. Best checkpoint copied to `models/<tag>_best.pt`.

### 3.4 Metrics (`metrics.py`, 9 unit tests)

- Greedy score-ordered matching per class, each GT matched once.
- 101-point interpolated AP (COCO style), mAP@0.5 and mAP@0.5:0.95.
- Per-class P/R/F1 at a fixed operating confidence (0.25).
- Confusion matrix (class-agnostic assignment so class confusions are visible).
- Per-condition recall: night, crowded (≥8 vehicles), small (<32×32 px), occluded (≥30% covered).
- Paired image-level bootstrap for the improvement CI.

Run the tests any time:
```bash
python tests/test_metrics.py
```

### 3.5 Comparison (`compare.py`)

Both models are scored on the **same resampled images**, which gives a confidence interval for ΔmAP@0.5 and a one-sided p-value. A positive gain whose CI excludes zero is defensible; a point estimate alone is not.

### 3.6 Error analysis (`error_analysis.py`)

Per test image: TP/FP/FN counts, plus 3×3 annotated galleries:
- **red** = false positive, **green** = correct, **orange dashed** = missed GT.
- Per-condition recall table and auto-generated observations, with `TODO` slots for your own reading of the images.

---

## 4. Training notes

Why YOLO11s and not YOLOv8 / YOLO26: see **`docs/MODEL_CHOICE.md`**. Short version:
the detector is YOLO11s (not v8); "v8" only appears as a label-export format and in
YOLO-World. YOLO26 is available and tested, and is planned as an ablation with its
own COCO baseline.

| Setting | Default | Why |
|---|---|---|
| model | `yolo11n.pt` | trains in minutes, strong baseline |
| imgsz | 640 | matches pretraining, catches small vehicles |
| batch | 16 | fits T4 16 GB |
| epochs | 80 | with patience 20 |
| optimizer | auto | SGD/AdamW chosen by Ultralytics |

- **Colab T4:** ~1.5–2.5 min/epoch at 640 → 45–70 min.
- **CPU:** use `--imgsz 320 --batch 4 --epochs 15` for a sanity run, not for final numbers.
- Out of memory? Halve `--batch`, then `--imgsz`.
- Improve accuracy after the pipeline is solid: `--model yolo11s.pt`, 120 epochs, then compare three models in the report.

---

## 5. Demo

```bash
python -m src.app --weights models/yolo11n_best.pt
python -m src.app --weights models/yolo11n_best.pt --share     # public link
```
Upload/webcam, confidence and NMS sliders, per-class counts, face blur on by default, detection table with boxes.

For the presentation, record a 60–90 s screen capture as a backup in case the live demo fails.

---

## 6. Deliverables checklist

- [ ] `notebooks/Karachi_Vehicle_Detection_Colab.ipynb` runs top to bottom
- [ ] `README.md` updated with your final numbers and dataset description
- [ ] `data/processed/karachi-local-vehicles/DATASET_CARD.md`
- [ ] `results/eval_baseline.json`, `results/eval_<tag>.json`, `results/comparison_*.json`
- [ ] `results/train_<tag>.json`
- [ ] `reports/figures/` — PR curves, confusion matrices, comparison chart
- [ ] `reports/galleries/<tag>/` — FP / FN / correct galleries
- [ ] `reports/REPORT_DRAFT.md` → your 8–10 page PDF
- [ ] `models/<tag>_best.pt` or a Drive link
- [ ] Gradio demo video + live demo
- [ ] AI-use disclosure paragraph in the report

---

## 7. Troubleshooting

| Symptom | Fix |
|---|---|
| `No sources found under data/raw/` | run `python -m src.bootstrap_idd --limit 1200` |
| `No training instances for: chingchi...` | expected on bootstrap data; collect/annotate those classes |
| `data.yaml names ... != config classes` | regenerate with `prepare_dataset --clean` |
| CUDA out of memory | `--batch 8`, then `--imgsz 512` |
| `cv2.CascadeClassifier` missing | `pip install "opencv-python>=4.9,<5"` (OpenCV 5 moved the Haar API) |
| Bootstrap download stalls | re-run; it is resumable (existing files are overwritten, not duplicated) |
| HuggingFace rate limit | wait, or lower `--limit` |
| Training loss NaN | `--no-amp`, lower `lr0` to 0.005 |
| Gradio share link fails | use `--host 0.0.0.0`; on Colab `--share` needs outbound access |

---

## 8. Honest limitations

- The data is a **South Asian proxy, not Karachi**. IDD is Indian; DhakaAI (if used) is Bangladeshi. No claim is made that the model generalises to Karachi traffic.
- `chingchi`, `suzuki_pickup` and `loader_truck` have **0 public credential-free instances** and are marked *insufficient*. Their AP is `n/a`, not a model failure.
- The dataset is small; per-class AP for rare classes has wide CIs.
- Grouped splitting prevents leakage, but the bootstrap treats images as independent, so CIs are slightly too narrow (frames from one clip are correlated).
- The baseline is a single COCO model; YOLO-World / Grounding DINO would be a harder baseline.
- P/R/F1 are reported at one operating point; AP integrates over confidence.

**Claims that are not supported:** "works on Karachi roads", "detects all six classes", "COCO cannot detect rickshaws" (it localises many but cannot name them), and any absolute-gain claim without the CI.

---

## 9. AI-use disclosure

AI assistance was used **with the instructor's explicit permission** for:

- implementing the training/evaluation pipeline, dataset conversion and inspection tooling,
- the Gradio demo and documentation scaffolding,
- the script that assembles the report from result files.

AI did **not** annotate any image, did **not** invent any number, and did **not** write the analysis or conclusions. Every reported number is produced by the scripts in this repository from the described data. Both members can explain the dataset split, the AP computation, the baseline mapping, the class-map decisions and the error modes in the oral defence. Human-verification duties are listed in `docs/MANUAL_DOWNLOADS.md` and `docs/ANNOTATION_GUIDE.md`.

---

## 10. Team

| Name | Roll No. | Responsibilities |
|---|---|---|
| Abdul Ahad | 23K-0883 | data pipeline, baseline, fine-tuning, metrics, demo, README |
| Moksh Kumar | 23K-0893 | data collection, annotation QA, error analysis, report |
| Both | — | 50% of footage and annotations, presentation, defence |
