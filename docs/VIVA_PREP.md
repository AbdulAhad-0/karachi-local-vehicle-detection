# Viva & Presentation Prep — Karachi Local Vehicle Detection

Ye document poore project ka **viva-ready** summary hai. Har number repo ke
`results/` files se aaya hai, is liye examiner cross-check kare to match karega.

---

## 1. 60-second pitch (yaad kar lo)

> "COCO-trained detectors ke paas `rickshaw` class hi nahi hoti. Karachi ki
> traffic mein rickshaw aur motorcycle bohat bara hissa hain, is liye off-the-shelf
> model unhein ya miss karta hai ya car/bus bana deta hai. Hum ne ek COCO YOLO
> baseline aur ek fine-tuned YOLO11l ko **same 139-image test split** par compare
> kiya. Baseline ka mAP@0.5 **0.259** tha, fine-tuned ka **0.742** — 186% relative
> improvement. Rickshaw AP **0.000 se 0.706** ho gaya. Gain ka paired-bootstrap
> 95% CI **[+0.426, +0.541]** hai, yani ye sampling noise nahi. Scope 3 classes
> hai kyunki sirf inhi ke annotated boxes available thay — instructor-approved."

---

## 2. Cheat sheet (exact numbers)

| Cheez | Number |
|---|---|
| Dataset | 6,448 images, 27,163 boxes |
| Train / Val / Test | 4,909 (19,644) / 1,400 (6,860) / **139 (659)** |
| Per-class boxes (total) | rickshaw 6,795 · bus 5,809 · motorcycle 14,559 |
| Test per-class GT | rickshaw 142 · bus 89 · motorcycle 428 |
| Baseline | COCO **yolo11s**, 640 px, no fine-tune |
| Baseline mAP@0.5 / mAP@0.5:0.95 | **0.2593 / 0.1661** |
| Baseline P / R | 0.2793 / 0.2640 |
| Final model | **yolo11l**, 768 px, 70 epochs, batch 4, TTA |
| Training time | **5.7 h** on Kaggle T4 (~343 min) |
| Best epoch | **60 / 70** (val mAP@0.5 0.71496) |
| Final mAP@0.5 / mAP@0.5:0.95 | **0.7424 / 0.5108** |
| Final P / R / F1 (@conf 0.25) | **0.6272 / 0.7071 / 0.6648** |
| 95% CI (final mAP@0.5) | **[0.7024, 0.7825]** |
| Paired gain vs baseline | **+0.4810**, CI **[+0.4259, +0.5411]**, p = 0.0033 |
| Per-class AP@0.5 | rickshaw **0.706** · bus **0.816** · motorcycle **0.706** |
| Errors @ conf 0.25 | 277 FP, 193 FN (29.3% miss rate) |
| Recall: crowded / small / occluded | 0.617 / 0.637 / 0.661 (all 0.707) |
| Ensemble (4 models, WBF) | **0.7518**, CI [0.708, 0.798] — variant, not final |
| Ensemble vs single | +0.0094, CI [−0.0001, +0.0430] → borderline |

**Ablations:**

| Run | Model | imgsz | mAP@0.5 |
|---|---|---:|---:|
| E4 (final) | yolo11l | 768 | **0.7424** |
| E1 | yolo11m | 896 | 0.7167 |
| E2 | yolo11s | 1024 | 0.7092 |
| E3 | yolo26m | 768 | 0.7077 |
| D | yolo26s | 640 | 0.6187 |
| B | yolo11s, IDD only | 640 | 0.6193 |
| C | yolo11s, IDD+DhakaAI | 640 | 0.5934 |

---

## 3. Project ka logic (5 steps)

### Step 1 — Problem
- COCO ke 80 classes mein `rickshaw` nahi hai.
- Model box bana sakta hai lekin **naam galat** dega (car/bus).
- Is liye ye **representational failure** hai, sirf localisation failure nahi.
- Intended use: traffic monitoring / counting. Out of scope: enforcement, plate reading, surveillance.

### Step 2 — Data
- **IDD** (India Driving Dataset): 1,386 + 1,977 + 2,000 = 5,363 images. Visual check ke baad `autorickshaw → rickshaw`, `bus → bus`, `motorcycle → motorcycle`.
- **DhakaAI**: 3,498 images mein se **2,488** use hui (1,010 mein koi mapped class nahi thi). `CNG three-wheeler → rickshaw`, `bus/minibus → bus`, `motorbike/scooter → motorcycle`. Cycle-rickshaw aur heavy-goods categories drop ki gayi — visual inspection ke baad, kyunki wo Karachi wali vehicle nahi hain.
- **Karachi Transport dataset**: sirf classification (folders), boxes nahi. Is liye sirf **qualitative check** ke liye use hua: 60 images/class par model ne Bus 73.3%, Bike 68.3%, Rickshaw 61.7% images mein expected class detect ki. **Ye mAP nahi hai.**

### Step 3 — Leakage control (viva ka favourite sawal)
1. Split **clip/group** par hota hai, frame par nahi — ek hi video ke consecutive frames train aur test dono mein nahi jaate.
2. **dHash** (difference hash) se exact/near duplicates remove; Hamming distance ≤ 6 duplicate maana.
3. **Pinned test groups**: test split IDD ke manifest se fix hai — har experiment same 139 images par.
4. **Leakage guard**: dataset expand karte waqt har test image ka hash check hota hai; train/val ka near-duplicate frame drop ho jata hai.
5. Seed = 42.

### Step 4 — Baseline vs fine-tune
- Baseline: COCO `yolo11s`, 640 px, **koi training nahi**.
- Mapping: `bus→bus`, `motorcycle→motorcycle`, baaki road-vehicle COCO classes → ek `other_vehicle` column, baqi sab discard.
- Is liye baseline ka **rickshaw AP structurally 0** hai (class hi nahi).
- Lekin baseline **andha nahi**: class-agnostic coverage = **35.2% rickshaws (50/142)** par koi na koi box lagta hai — bas naam galat hota hai. Ye hamara strongest qualitative finding hai.
- Fine-tune: `yolo11l.pt` se start, 70 epochs, 768 px, batch 4, cosine LR, patience 20, best checkpoint val mAP@0.5:0.95 se.

### Step 5 — Evaluation
- Apna COCO-style evaluator: `src/metrics.py`.
- Greedy matching, har GT box sirf ek prediction se match hota hai.
- AP = 101-point interpolated precision-recall curve ka area, IoU 0.50 par (mAP@0.5) aur 0.50:0.95 average (mAP@0.5:0.95).
- P/R/F1 fixed operating point **conf ≥ 0.25** par.
- **Paired image-level bootstrap**: 300 dafa same images resample, dono models ko same sample par score kiya, difference ka 95% CI.
- **TTA** (test-time augmentation): flip/scale predictions merge — sirf final model par, taake comparison conservative rahe.

---

## 4. Results ka matlab (kaise present karna)

1. **Overall:** 0.259 → 0.742 (+0.483 absolute, +186% relative). CI zero se door.
2. **Rickshaw:** 0.000 → 0.706. Ye headline hai: jo class model bana hi nahi sakta tha, ab 70% AP par detect hoti hai.
3. **Bus:** 0.816 — sab se easy, bara aur distinct object.
4. **Motorcycle:** 0.706 — 428 GT boxes, sab se zyada; chhote aur occluded hone ke bawajood 0.7.
5. **Error buckets:** crowded 0.617, small 0.637, occluded 0.661 — yani bheer, chhota size aur occlusion asli problems hain, class confusion nahi.
6. **Confusion matrix:** off-diagonal mass bohat kam; zyada tar errors **miss** hain (background column), galat class nahi.
7. **Ensemble:** 0.7518 tak jata hai lekin precision gir jati hai (0.53) aur gain ka CI zero ko touch karta hai; parameters test par tune thay — is liye **primary result single model** hai. Ye honesty examiner ko impress karti hai.

---

## 5. Viva Q&A (ratta maar lo)

**Q1. Problem exactly kya hai?**
COCO mein rickshaw class nahi. Model rickshaw par box laga sakta hai lekin usay car/bus kehta hai. Hamara claim: fine-tuning label space fix karti hai aur AP 0 se 0.706 le jati hai.

**Q2. Accuracy kyun nahi, mAP kyun?**
Detection mein ek image par kai objects hotay hain, koi single label nahi. AP precision-recall ko confidence ke upar integrate karta hai aur localisation (IoU) ko bhi count karta hai. Accuracy se FP/FN aur box quality chhup jati hai.

**Q3. IoU kya hai?**
Intersection over Union — predicted box aur GT box ke overlap ka area divided by union area. 0.5 ka matlab 50% overlap.

**Q4. mAP@0.5 aur mAP@0.5:0.95 mein farq?**
mAP@0.5 sirf 0.5 IoU par; mAP@0.5:0.95 10 thresholds (0.50 se 0.95, step 0.05) ka average — stricter localisation. Hamara 0.511 is liye kam hai kyunki boxes tight nahi hotay.

**Q5. Sirf 3 classes kyun?**
Jo vehicle categories annotated data mein maujood hain aur jo instructor ne approve ki. Hum sirf usi scope ko report karte hain jiske liye ground truth hai — khali classes ke fake numbers nahi dete.

**Q6. Data Karachi ka nahi, phir claim kya?**
Ye **South Asian proxy** hai (IDD India, DhakaAI Bangladesh). Hum Karachi par generalisation claim nahi karte. Karachi data sirf qualitative check ke liye use hua (presence rates). Report mein ye limitation likhi hui hai.

**Q7. Leakage kaise roka?**
Grouped clip split + dHash dedupe + pinned test groups + hash-based leakage guard. Isi liye test kabhi training mein nahi aata.

**Q8. Baseline ko unfair advantage ya disadvantage?**
Baseline standard COCO config (640, no TTA) par hai; hamara final model 768 + TTA par. TTA humein thora advantage deta hai, lekin gap 0.48 itna bara hai ke is se explain nahi hota. Baseline ko bhi TTA dein to bhi rickshaw AP 0 hi rahega — class hi nahi hai.

**Q9. 0.742 hi kyun, 0.9 kyun nahi?**
Data proxy hai, test sirf 139 images, motorcycle chhote/occluded hain, aur labels bhi perfect nahi. 0.75 ke qareeb pahunch gaye; 0.8 ke liye Karachi ka apna annotated data chahiye.

**Q10. Ensemble final kyun nahi?**
0.7518 vs 0.7424, lekin gain ka CI [−0.0001, +0.043] zero ko touch karta hai, precision 0.63 se 0.53 gir jati hai, aur WBF parameters test par tune hue thay. Is liye single model primary hai.

**Q11. YOLO26 kyun test kiya?**
Newer architecture check karna tha. YOLO26m@768 = 0.7077, YOLO11l se kam. Yani model generation se zyada **capacity + resolution + data** matter karta hai.

**Q12. TTA kya hai?**
Test-time augmentation: image ke flip/scale versions par predict karke boxes merge karna. Recall thora better hota hai; final model ke saare numbers TTA ke saath hain.

**Q13. Bootstrap kyun?**
Test set chhota hai (139). Image-level resampling se pata chalta hai ke gain chance se hai ya nahi. Paired is liye ke dono models same resampled images par score hotay hain.

**Q14. Sab se kamzor class?**
Rickshaw aur motorcycle dono 0.706 par; rickshaw ke sirf 142 test boxes hain is liye CI wide hai. Bus 0.816.

**Q15. Errors kahan hoti hain?**
277 FP, 193 FN. Crowded scenes (8+ vehicles) mein recall 0.617, chhote objects (<32×32 px) par 0.637, 30%+ occluded par 0.661. Matlab bheer aur scale main problem hain, class confusion nahi.

**Q16. Confusion matrix kya dikhati hai?**
Row = ground truth, column = prediction. Diagonal = correct. Hamare case mein zyada mass diagonal par hai; bara off-diagonal block "background" column hai — yani missed detections, galat label nahi.

**Q17. Coverage 35.2% ka matlab?**
COCO baseline 142 rickshaws mein se 50 par koi box lagata hai (label chahe car ho ya bus). Yani wo dekhta hai lekin naam nahi de sakta. Fine-tuning dono karti hai.

**Q18. Overfitting kaise roka?**
Transfer learning (COCO weights), default augmentation, early stopping (patience 20), best checkpoint validation par select, grouped held-out test. Train/val curves bhi report mein hain.

**Q19. Novelty kya hai?**
Nayi architecture nahi. Contribution: (a) leakage-free, reproducible 3-class pipeline, (b) controlled baseline-vs-fine-tuned comparison with paired CI, (c) per-condition error analysis, (d) honest evaluation of ensemble, (e) working demo + public repo. Ye bolo, "state of the art" mat bolo.

**Q20. Aage kya karoge?**
Karachi ka apna annotated test set, night/occlusion/crowded data, tracking + counting, open-vocabulary baseline (YOLO-World / Grounding DINO), bara test set.

**Q21. Ethics?**
Faces blur by default, plates blur optional, no surveillance/enforcement use, human review required, public datasets apni licences ke tehat.

**Q22. AI use?**
Coding/debugging help instructor ki permission se; AI ne koi image annotate nahi ki, koi number invent nahi kiya; saare numbers repo ke scripts se generate hote hain.

---

## 6. Presentation plan (12 min: 8 talk + 2 demo + 2 Q&A)

| Time | Slide | Kya bolna |
|---|---|---|
| 0:00 | Title | Naam, roll, repo link. Ek line: "COCO mein rickshaw nahi hoti — hum usay detect karna sikhate hain." |
| 0:45 | Problem | Karachi road photo; 3 bullets: class missing, model car/bus kehta hai, counting fail. |
| 1:45 | Data | Sources table + 6,448 images/27,163 boxes; 70/20/10. |
| 2:45 | Data quality | Clip split, dedupe, visual mapping. "Near-duplicate leakage se mAP inflate hota hai." |
| 3:30 | Method | Pipeline diagram: data → baseline → fine-tune → eval. Hyperparameters table. |
| 4:30 | Results | 0.259 → 0.742, rickshaw 0 → 0.706, CI [+0.426, +0.541]. |
| 5:30 | Per-class + PR | Bar chart + PR curves; bus easiest, motorcycle recall headroom. |
| 6:15 | Confusion + errors | 3×3 matrix; crowded 0.617 / small 0.637 / occluded 0.661. |
| 7:00 | Ensemble + ablations | 0.752 variant, CI zero touch karta hai; YOLO26 ne improve nahi kiya. |
| 7:30 | Limitations | Proxy data, 139 test images, 3-class scope, no tracking. |
| 8:00 | Conclusion + future | 3 next steps; ethics one line. |
| 8:30 | Demo | Live Gradio ya recorded video. |

**Speaker split (3 members):**
- Member 1: problem, data, method (0:00–4:30)
- Member 2: results, errors, ensemble (4:30–7:30)
- Member 3: limitations, conclusion, demo (7:30–10:00)

---

## 7. Demo — 3 tarike (pehla best, baqi backup)

### Option A — Gradio app (live, recommended)

```bash
python -m src.app --weights models/xl_yolo11l_768_best.pt --imgsz 768
```

- Browser: **http://127.0.0.1:7860**
- App boot hone mein ~20–30 second leta hai (weights load).
- `--share` mat lagao jab tak internet/Colab na ho; local viva ke liye zaroorat nahi.
- Default weights `models/best.pt` hai jo exist nahi karta — is liye `--weights` lazmi pass karo. Default imgsz 640 hai — 768 pass karo (model isi par train hai).

**Show karne ka order (2 minute):**

1. Held-out test image upload karo (ya `dataset_sample/images/` se koi).
2. Conf 0.25 par — labels + confidence dikhao.
3. Slider 0.6 par le jao — kam confident boxes gayab; "precision/recall trade-off" bolo.
4. Face blur default ON hai — ethics ka point bolo.
5. Ek crowded image dikhao — missed motorcycles khud point out karo.
6. "Rickshaw 0.9 confidence, baseline isay car/bus kehta tha" — headline repeat karo.

### Option B — no-browser CLI (sab se reliable)

```bash
python scripts/demo_predict.py --conf 0.30
```

- Ye held-out **test** images par chalta hai aur annotated copies `demo_output/` me likhta hai.
- Apni image: `python scripts/demo_predict.py "C:\path\photo.jpg"`
- Apna folder: `python scripts/demo_predict.py --source <folder>` (ya seedha paths do).
- Har image ke saath printed summary: `Rickshaw 3, Motorcycle 2` etc. — console par hi dikha sakte ho.

### Option C — laptop/GPU fail ho jaye

- Committed annotated examples: **`reports/demo/`** (3 test images, boxes + labels already drawn).
- Galleries: `reports/galleries/xl_yolo11l_768/gallery_correct.jpg` (9-image montage).
- Pehle se 30-second screen recording bana lo (phone me bhi).

**Pre-viva checklist:** app ek dafa chala kar band karo (model cache warm), browser tab khol lo, test image desktop par rakh lo, aur `demo_output/` ke images bhi khol lo — internet/GPU ki zaroorat nahi.

---

## 8. Ye kabhi mat bolna

- "80% accuracy" / "85% accurate" — hamare paas accuracy metric hi nahi.
- "Karachi ki har road par kaam karta hai" — proxy data hai.
- "COCO rickshaw detect nahi kar sakta" — wo 35.2% par box lagata hai, bas naam nahi de sakta. Ye nuance bolo.
- "Ensemble hamara final model hai" — nahi, single model hai.
- "Hum ne 6 classes detect ki" — scope 3 classes hai.
- "State of the art" — ye controlled comparison hai, SOTA claim nahi.

---

## 9. File references (agar examiner poochhe "dikhao")

| Cheez | File |
|---|---|
| Final metrics | `results/eval_xl_yolo11l_768.json` |
| Baseline metrics | `results/eval_baseline_xl.json` |
| Paired comparison + CI | `reports/comparison_baseline_xl_xl_yolo11l_768.md` |
| Per-epoch curve | `results/train_xl_yolo11l_768_epochs.csv` |
| Error analysis | `reports/error_analysis_xl_yolo11l_768.md` |
| Confusion / PR / bars | `reports/figures/` |
| Dataset card | `reports/DATASET_CARD.md` |
| Report | `report/Karachi_Local_Vehicle_Detection_Final_Report.pdf` |
| Offline demo images | `reports/demo/` |
| CLI demo script | `scripts/demo_predict.py` |
| Repo | https://github.com/AbdulAhad-0/karachi-local-vehicle-detection |

---

## 10. Last-10-minutes checklist

- [ ] 3 numbers yaad: **0.259 → 0.742**, **rickshaw 0 → 0.706**, **CI [+0.426, +0.541]**.
- [ ] 3 limitations yaad: proxy data, 139 test images, 3-class scope.
- [ ] 3 failure conditions yaad: crowded 0.617, small 0.637, occluded 0.661.
- [ ] Baseline ka naam: **COCO yolo11s @640**.
- [ ] Final ka naam: **yolo11l @768, 70 epochs, TTA, best epoch 60**.
- [ ] Demo command + ek sample image ready.
- [ ] Repo link + report PDF phone par bhi khol lo.
