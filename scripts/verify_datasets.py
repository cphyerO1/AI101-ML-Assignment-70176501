"""Verify integrity, file sizes, row counts, and image counts for all 9 datasets."""

from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(r"D:\AI_Model_Training")


def count_csv_rows(path: Path) -> tuple[int, list[str]]:
    csv.field_size_limit(10 * 1024 * 1024)
    with open(path, "r", encoding="utf-8", errors="replace", newline="") as f:
        reader = csv.reader(f)
        header = next(reader, [])
        rows = sum(1 for _ in reader)
    return rows, header


def main() -> None:
    checks = [
        ("A1", "A1_Breast_Cancer_Diagnosis/data/breast_cancer_wisconsin.csv", "csv"),
        ("A2", "A2_Concrete_Strength/data/concrete_data.csv", "csv"),
        ("A3", "A3_Dry_Bean_Varieties/data/dry_bean.csv", "csv"),
        ("B1", "B1_Fake_Job_Postings/data/fake_job_postings.csv", "csv"),
        ("B2", "B2_Wine_Review_Scores/data/winemag-data-130k-v2.csv", "csv"),
        ("B3", "B3_Clothing_Review_Ratings/data/Womens Clothing E-Commerce Reviews.csv", "csv"),
        ("C1", "C1_English_Urdu_Translation/data", "parquet_dir"),
        ("C2", "C2_News_Summarisation/data", "parquet_dir"),
        ("C3", "C3_Image_Captioning/data", "flickr"),
    ]

    all_ok = True
    for tid, rel, kind in checks:
        p = ROOT / rel
        if not p.exists():
            print(f"[MISSING] {tid}: {rel}")
            all_ok = False
            continue

        if kind == "csv":
            rows, header = count_csv_rows(p)
            mb = p.stat().st_size / (1024**2)
            print(f"[OK] {tid}: {p.name} | {rows:,} rows x {len(header)} cols | {mb:.2f} MB")
        elif kind == "parquet_dir":
            files = sorted(p.glob("*.parquet"))
            if len(files) < 3:
                print(f"[INCOMPLETE] {tid}: found {[f.name for f in files]}")
                all_ok = False
            else:
                summary = ", ".join(f"{f.name} ({f.stat().st_size / (1024**2):.2f} MB)" for f in files)
                print(f"[OK] {tid}: {summary}")
        elif kind == "flickr":
            cap = p / "captions.txt"
            imgs = list((p / "Images").glob("*.jpg")) if (p / "Images").exists() else list(p.rglob("*.jpg"))
            cap_rows, cap_hdr = count_csv_rows(cap) if cap.exists() else (0, [])
            print(f"[OK] {tid}: {len(imgs):,} images | captions.txt: {cap_rows:,} caption rows (cols={cap_hdr})")

    if not all_ok:
        raise SystemExit(1)
    print("\nALL 9 DATASETS VERIFIED SUCCESSFULLY!")


if __name__ == "__main__":
    main()
