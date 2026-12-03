"""Run detection on images and save annotated copies (no web UI needed).

Useful as a viva fallback when a browser/Gradio is not available.

Usage:
    python scripts/demo_predict.py                       # 4 sample images
    python scripts/demo_predict.py path/to/a.jpg path/to/b.jpg --conf 0.25
    python scripts/demo_predict.py --source folder/ --out demo_output

Outputs annotated JPEGs plus a one-line count summary per image.
"""

from __future__ import annotations

import argparse
import sys
from collections import Counter
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.app import draw  # noqa: E402
from src.common import MODELS_DIR, PROJECT_ROOT, active_classes, display_name  # noqa: E402
from src.privacy import blur_faces  # noqa: E402


def pick_samples(n: int = 4) -> list[Path]:
    """Pick a few held-out test images, one per class, plus a crowded one."""
    root = PROJECT_ROOT / "data" / "processed" / "combined"
    img_dir = root / "images" / "test"
    lbl_dir = root / "labels" / "test"
    pairs: list[tuple[Path, dict[int, int], int]] = []
    if img_dir.exists() and lbl_dir.exists():
        for lbl in sorted(lbl_dir.glob("*.txt")):
            img = img_dir / (lbl.stem + ".jpg")
            if not img.exists():
                img = img_dir / (lbl.stem + ".png")
            if not img.exists():
                continue
            counts: dict[int, int] = {}
            total = 0
            for line in lbl.read_text(encoding="utf-8", errors="ignore").splitlines():
                parts = line.split()
                if len(parts) >= 5:
                    cid = int(float(parts[0]))
                    counts[cid] = counts.get(cid, 0) + 1
                    total += 1
            pairs.append((img, counts, total))
    if pairs:
        chosen: list[Path] = []
        for cid in (0, 4, 5):
            ranked = sorted((p for p in pairs if p[1].get(cid)), key=lambda p: -p[1][cid])
            for img, _, _ in ranked:
                if all(img != c for c in chosen):
                    chosen.append(img)
                    break
        crowded = max(pairs, key=lambda p: p[2])[0]
        if crowded not in chosen:
            chosen.append(crowded)
        return chosen[:n]

    # Fallback: committed sample images (works on a fresh clone without the 10 GB dataset).
    sample_dir = PROJECT_ROOT / "dataset_sample" / "images"
    return sorted(sample_dir.glob("*.jpg"))[:n]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("images", nargs="*", type=Path)
    ap.add_argument("--weights", type=Path, default=MODELS_DIR / "xl_yolo11l_768_best.pt")
    ap.add_argument("--out", type=Path, default=PROJECT_ROOT / "demo_output")
    ap.add_argument("--imgsz", type=int, default=768)
    ap.add_argument("--conf", type=float, default=0.25)
    ap.add_argument("--iou", type=float, default=0.45)
    ap.add_argument("--device", default=None)
    ap.add_argument("--no-face-blur", action="store_true")
    args = ap.parse_args()

    from ultralytics import YOLO

    paths = args.images or pick_samples()
    if not paths:
        raise SystemExit("No images found. Pass paths explicitly.")
    args.out.mkdir(parents=True, exist_ok=True)

    model = YOLO(str(args.weights))
    names = {int(k): str(v) for k, v in (model.names or {}).items()}
    active = set(active_classes())
    names = {k: v for k, v in names.items() if v in active}
    if not names:
        raise SystemExit("Checkpoint has none of the active classes.")

    for path in paths:
        img = cv2.imread(str(path))
        if img is None:
            print(f"skip unreadable: {path}")
            continue
        res = model.predict(img, imgsz=args.imgsz, conf=args.conf, iou=args.iou,
                            verbose=False, device=args.device)[0]
        boxes = []
        if res.boxes is not None and len(res.boxes):
            xyxy = res.boxes.xyxy.detach().cpu().numpy()
            cls = res.boxes.cls.detach().cpu().numpy().astype(int)
            sc = res.boxes.conf.detach().cpu().numpy()
            boxes = [(b, c, s) for b, c, s in zip(xyxy, cls, sc) if names.get(int(c))]
        shown = draw(img, boxes, names, list(names.values()))
        if not args.no_face_blur:
            shown, _ = blur_faces(shown)
        out_path = args.out / f"{path.stem}_detected.jpg"
        cv2.imwrite(str(out_path), shown)
        counts = Counter(display_name(names[int(c)]) for _, c, _ in boxes)
        summary = ", ".join(f"{k} {v}" for k, v in counts.most_common()) or "no detections"
        print(f"{path.name}: {len(boxes)} boxes ({summary}) -> {out_path}")

    print(f"\nSaved to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
