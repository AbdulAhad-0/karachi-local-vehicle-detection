"""Download Kaggle kernel outputs and merge results into this repository.

The remote kernels write `artifacts_<TAG>.zip` containing results/, reports/ and
models/. This script downloads each kernel's output, extracts the zip, and copies
the metrics/report/model files into the local project so `src.report` and the
demo can use them.

Usage
-----
    python scripts/collect_kaggle_results.py                 # B, C, D defaults
    python scripts/collect_kaggle_results.py --kernels dlp-c-combined-yolo11s
    python scripts/collect_kaggle_results.py --list           # show status first
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
USER = "abdulahad007011"
DEFAULT_KERNELS = [
    "dlp-b-idd-yolo11s",
    "dlp-c-combined-yolo11s",
    "dlp-d-yolo26s",
]
OUT = ROOT / "kaggle_out"


def status(slug: str) -> str:
    r = subprocess.run(["kaggle", "kernels", "status", f"{USER}/{slug}"],
                       capture_output=True, text=True)
    text = (r.stdout + r.stderr).strip().splitlines()
    return text[-1] if text else "unknown"


def download(slug: str) -> Path | None:
    dest = OUT / slug
    dest.mkdir(parents=True, exist_ok=True)
    print(f"downloading output of {slug} -> {dest}")
    r = subprocess.run(["kaggle", "kernels", "output", f"{USER}/{slug}", "-p", str(dest)],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print("  failed:", (r.stderr or r.stdout).strip()[-300:])
        return None
    return dest


def merge(dest: Path) -> list[str]:
    merged: list[str] = []
    zips = sorted(dest.glob("artifacts_*.zip"))
    if not zips:
        print("  no artifacts_*.zip found")
        return merged

    with tempfile.TemporaryDirectory() as tmp:
        for z in zips:
            with zipfile.ZipFile(z) as zf:
                zf.extractall(tmp / z.stem)
        extracted = tmp / zips[0].stem
        for sub in ("results", "reports", "models"):
            src = extracted / sub
            if not src.exists():
                continue
            dst = ROOT / sub
            dst.mkdir(parents=True, exist_ok=True)
            for f in src.rglob("*"):
                if f.is_dir():
                    continue
                if f.suffix == ".pt" and (dst / f.name).exists():
                    continue
                target = dst / f.relative_to(src)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(f, target)
                merged.append(str(target.relative_to(ROOT)))
    return merged


def summarise() -> None:
    print("\nEvaluation results found locally:")
    rows = []
    for p in sorted((ROOT / "results").glob("eval_*.json")):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        rows.append((d.get("tag", p.stem), d.get("n_images"), d.get("map50"),
                     d.get("map50_95"), d.get("per_class", {}).get("rickshaw", {}).get("ap50")))
    if not rows:
        print("  none")
        return
    print(f"  {'tag':<24}{'imgs':>6}{'mAP50':>9}{'mAP50-95':>10}{'rick AP':>9}")
    for tag, n, m50, m5095, rick in rows:
        def f(v):
            return "n/a" if v is None else f"{v:.3f}"
        print(f"  {str(tag):<24}{str(n):>6}{f(m50):>9}{f(m5095):>10}{f(rick):>9}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--kernels", nargs="+", default=DEFAULT_KERNELS)
    ap.add_argument("--list", action="store_true", help="only print status")
    ap.add_argument("--skip-running", action="store_true", default=True)
    args = ap.parse_args()

    if args.list:
        for k in args.kernels:
            print(f"{k}: {status(k)}")
        summarise()
        return 0

    for slug in args.kernels:
        st = status(slug)
        print(f"\n{slug}: {st}")
        if "COMPLETE" not in st:
            if args.skip_running:
                print("  skipped (not complete)")
                continue
        dest = download(slug)
        if dest is None:
            continue
        merged = merge(dest)
        print(f"  merged {len(merged)} files")

    summarise()
    return 0


if __name__ == "__main__":
    sys.exit(main())
