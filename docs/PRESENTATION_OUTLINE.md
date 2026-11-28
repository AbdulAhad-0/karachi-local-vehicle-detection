# Presentation Outline (10 minutes + 2 min demo)

Aim for **12–14 slides**, one idea per slide, big figures, almost no text.
Total talking time 8 minutes, leaving 2 minutes for the live demo and questions.

---

## 0:00 – 0:45 | Title
- Project title, names, rolls.
- One line: "COCO has no class for rickshaws, chingchis or loaders — we fix that."

## 0:45 – 1:45 | The problem (1 slide)
- Full-bleed photo of a Karachi road.
- Three bullets: (1) these vehicles are unlabelled in COCO, (2) the model labels them as car/truck, (3) traffic counting fails.
- Say the numbers: our baseline cannot output four of six classes at all.

## 1:45 – 2:45 | Data (1–2 slides)
- Map or list of locations and times.
- Table: images / boxes per split.
- One line on grouped splitting: "frames from one clip never cross train/test — otherwise mAP is inflated."
- One line on privacy: faces blurred, plates blurred, no sensitive locations.

## 2:45 – 3:30 | Annotation (1 slide)
- Screenshot of the annotation tool.
- The six class thumbnails with one-line definitions.
- Double-annotation agreement number (e.g. "90% class agreement on 10% overlap").

## 3:30 – 4:30 | Method (1 slide)
- Pipeline diagram in five boxes: video → frames → annotation → fine-tune → evaluate.
- Hyper-parameters in a small table.
- The baseline mapping rule (bus→bus, motorcycle→motorcycle, car/truck→other).

## 4:30 – 6:15 | Results (2 slides)
- **Slide 1:** overall table baseline vs fine-tuned with Δ and CI.
- **Slide 2:** per-class AP bars + confusion matrix.
- Say the headline out loud: "mAP@0.5 went from X to Y, CI [a, b]."
- Mention class-agnostic coverage if the baseline localised rickshaws but could not name them.

## 6:15 – 7:30 | Error analysis (1–2 slides)
- Three images, one per failure mode: rickshaw/chingchi confusion, night, occlusion.
- For each: what happened, why, what would fix it.
- One success case where COCO failed and the fine-tuned model succeeded.

## 7:30 – 8:15 | Limitations & ethics (1 slide)
- Small dataset, one city, no tracking, single baseline.
- No surveillance, human review required.
- AI-use disclosure in one sentence.

## 8:15 – 9:00 | Conclusion (1 slide)
- Three sentences: gap, measured gain, next step.

## 9:00 – 11:00 | Live demo
- Upload a prepared photo (not a random one — pick a clear rickshaw scene).
- Move the confidence slider to show the precision/recall trade-off.
- Show the per-class counts panel.
- **Have a recorded video ready** in case the network fails.

## 11:00 – 12:00 | Questions
Prepare short answers for:
1. Why mAP@0.5 and not accuracy? (Detection has no single label; AP integrates over confidence and localisation.)
2. Why not just use YOLO-World? (Zero-shot is a fair alternative; we discuss it as future work and use it only for pre-annotation.)
3. How did you avoid overfitting? (Small model, augmentation, early stopping, grouped split, held-out test.)
4. Why is chingchi hard? (Same silhouette as rickshaw, different rear body, few examples.)
5. Is the improvement statistically real? (Paired bootstrap CI — quote it.)
6. What would you do with 10× more data? (More night/occlusion, per-class balance, larger model, tracking.)

---

## Demo checklist
- [ ] weights file exists and loads
- [ ] 3 test images ready in a folder
- [ ] confidence slider starts at 0.25
- [ ] face blur checkbox on
- [ ] backup screen recording
- [ ] laptop charged, Colab session pre-warmed (open the notebook 10 min before)

## Slide design
- One figure per slide, caption states the takeaway.
- Numbers at 28 pt minimum.
- No more than 6 bullets, ideally 3.
- Consistent colour: baseline grey, fine-tuned blue (same as `src/compare.py`).
