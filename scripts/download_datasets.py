"""Fast parallel downloader for all 9 AI-101 ML Assignment datasets (Pools A, B, C).

Uses Windows native curl.exe over IPv4 (-4) for fast, resilient HTTP/2 transfers,
runs up to 4 dataset downloads concurrently, and converts raw UCI files to CSV.
"""

from __future__ import annotations

import csv
import json
import subprocess
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(r"D:\AI_Model_Training")
CURL = r"C:\Windows\System32\curl.exe"


def curl_download(url: str, dest: Path, label: str, max_time: int = 900) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")
    cmd = [
        CURL,
        "-4",
        "-L",
        "--fail",
        "--silent",
        "--show-error",
        "--connect-timeout",
        "15",
        "--speed-time",
        "30",
        "--speed-limit",
        "1024",
        "--retry",
        "3",
        "--retry-delay",
        "2",
        "--max-time",
        str(max_time),
        "-A",
        "Mozilla/5.0 kagglehub/0.3.0",
        "-o",
        str(tmp),
        url,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0 or not tmp.exists() or tmp.stat().st_size == 0:
        err = res.stderr.strip() or f"exit code {res.returncode}"
        tmp.unlink(missing_ok=True)
        raise RuntimeError(f"curl failed for {label} ({url}): {err}")

    if dest.exists():
        dest.unlink()
    tmp.rename(dest)
    size_mb = dest.stat().st_size / (1024**2)
    print(f"[OK] {label} -> {dest.name} ({size_mb:.2f} MB)", flush=True)
    return dest


def curl_json(url: str) -> dict | list:
    cmd = [
        CURL,
        "-4",
        "-L",
        "--fail",
        "--silent",
        "--show-error",
        "--connect-timeout",
        "15",
        "--max-time",
        "30",
        "-A",
        "Mozilla/5.0",
        url,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if res.returncode != 0:
        raise RuntimeError(f"curl json failed for {url}: {res.stderr.strip()}")
    return json.loads(res.stdout)


def extract_zip_recursive(zip_path: Path, target_dir: Path) -> None:
    if not zipfile.is_zipfile(zip_path):
        head = zip_path.read_bytes()[:240]
        zip_path.unlink(missing_ok=True)
        raise RuntimeError(f"{zip_path.name} is not a valid ZIP archive. Head={head!r}")
    with zipfile.ZipFile(zip_path, "r") as zf:
        zf.extractall(target_dir)
    zip_path.unlink()
    for nested in list(target_dir.rglob("*.zip")):
        if zipfile.is_zipfile(nested):
            with zipfile.ZipFile(nested, "r") as nzf:
                nzf.extractall(nested.parent)
            nested.unlink()


def convert_wdbc_to_csv(data_dir: Path, csv_path: Path) -> None:
    wdbc = next(data_dir.rglob("wdbc.data"), None)
    if not wdbc:
        return
    base_feats = [
        "radius",
        "texture",
        "perimeter",
        "area",
        "smoothness",
        "compactness",
        "concavity",
        "concave_points",
        "symmetry",
        "fractal_dimension",
    ]
    cols = (
        ["id", "diagnosis"]
        + [f"{f}_mean" for f in base_feats]
        + [f"{f}_se" for f in base_feats]
        + [f"{f}_worst" for f in base_feats]
    )
    rows = []
    with open(wdbc, "r", encoding="utf-8") as fin:
        for line in fin:
            line = line.strip()
            if line:
                parts = line.split(",")
                if len(parts) == 32:
                    rows.append(parts)
    with open(csv_path, "w", newline="", encoding="utf-8") as fout:
        writer = csv.writer(fout)
        writer.writerow(cols)
        writer.writerows(rows)
    print(f"[CSV] Built {csv_path.name} ({len(rows)} rows)", flush=True)


def convert_arff_to_csv(data_dir: Path, csv_path: Path) -> None:
    arff = next(data_dir.rglob("*.arff"), None)
    if not arff:
        return
    cols: list[str] = []
    in_data = False
    rows: list[list[str]] = []
    with open(arff, "r", encoding="utf-8", errors="replace") as fin:
        for raw in fin:
            line = raw.strip()
            if not line or line.startswith("%"):
                continue
            low = line.lower()
            if not in_data:
                if low.startswith("@attribute"):
                    parts = line.split()
                    if len(parts) >= 2:
                        cols.append(parts[1].strip("'\""))
                elif low.startswith("@data"):
                    in_data = True
            else:
                rows.append([x.strip() for x in line.split(",")])
    if cols and rows:
        with open(csv_path, "w", newline="", encoding="utf-8") as fout:
            writer = csv.writer(fout)
            writer.writerow(cols)
            writer.writerows(rows)
        print(f"[CSV] Built {csv_path.name} from {arff.name} ({len(rows)} rows)", flush=True)


def task_a1() -> str:
    data_dir = ROOT / "A1_Breast_Cancer_Diagnosis" / "data"
    csv_path = data_dir / "breast_cancer_wisconsin.csv"
    if csv_path.exists() and csv_path.stat().st_size > 10_000:
        return "A1 skipped (already present)"
    zip_path = data_dir / "uci_17.zip"
    curl_download(
        "https://archive.ics.uci.edu/static/public/17/breast+cancer+wisconsin+diagnostic.zip",
        zip_path,
        "A1 Breast Cancer ZIP",
        max_time=120,
    )
    extract_zip_recursive(zip_path, data_dir)
    convert_wdbc_to_csv(data_dir, csv_path)
    return "A1 ready"


def task_a2() -> str:
    data_dir = ROOT / "A2_Concrete_Strength" / "data"
    csv_path = data_dir / "concrete_data.csv"
    if csv_path.exists() and csv_path.stat().st_size > 10_000:
        return "A2 skipped (already present)"
    zip_path = data_dir / "uci_165.zip"
    curl_download(
        "https://archive.ics.uci.edu/static/public/165/concrete+compressive+strength.zip",
        zip_path,
        "A2 Concrete Strength ZIP",
        max_time=120,
    )
    extract_zip_recursive(zip_path, data_dir)
    # Also try direct UCI data.csv (fast over IPv4)
    try:
        curl_download(
            "https://archive.ics.uci.edu/static/public/165/data.csv",
            csv_path,
            "A2 Concrete CSV",
            max_time=45,
        )
    except Exception as exc:
        print(f"[INFO] A2 direct CSV note ({exc}); raw Concrete_Data.xls is extracted.", flush=True)
    return "A2 ready"


def task_a3() -> str:
    data_dir = ROOT / "A3_Dry_Bean_Varieties" / "data"
    csv_path = data_dir / "dry_bean.csv"
    if csv_path.exists() and csv_path.stat().st_size > 100_000:
        return "A3 skipped (already present)"
    zip_path = data_dir / "uci_602.zip"
    try:
        # Primary: author Murat Koklu's official Kaggle mirror (fast CDN, identical ARFF/XLSX)
        curl_download(
            "https://www.kaggle.com/api/v1/datasets/download/muratkokludataset/dry-bean-dataset",
            zip_path,
            "A3 Dry Bean ZIP (Official Mirror)",
            max_time=180,
        )
    except Exception as exc:
        print(f"[WARN] Kaggle mirror note ({exc}); retrying UCI archive...", flush=True)
        curl_download(
            "https://archive.ics.uci.edu/static/public/602/dry+bean+dataset.zip",
            zip_path,
            "A3 Dry Bean ZIP (UCI)",
            max_time=300,
        )
    extract_zip_recursive(zip_path, data_dir)
    convert_arff_to_csv(data_dir, csv_path)
    return "A3 ready"


def download_kaggle(task_id: str, folder: str, slug: str, marker: str, max_time: int = 900) -> str:
    data_dir = ROOT / folder / "data"
    marker_path = data_dir / marker
    if marker_path.exists() and (marker_path.is_dir() or marker_path.stat().st_size > 1024):
        return f"{task_id} skipped (already present)"
    zip_path = data_dir / f"{task_id}_kaggle.zip"
    curl_download(
        f"https://www.kaggle.com/api/v1/datasets/download/{slug}",
        zip_path,
        f"{task_id} ({slug})",
        max_time=max_time,
    )
    print(f"[UNZIP] Extracting {task_id} ({folder})...", flush=True)
    extract_zip_recursive(zip_path, data_dir)
    return f"{task_id} ready"


def download_hf(task_id: str, folder: str, repo_id: str, config: str, fallbacks: dict[str, list[str]]) -> str:
    data_dir = ROOT / folder / "data"
    if (data_dir / "train.parquet").exists() and (data_dir / "test.parquet").exists():
        return f"{task_id} skipped (already present)"
    split_urls = fallbacks
    try:
        payload = curl_json(f"https://huggingface.co/api/datasets/{repo_id}/parquet/{config}")
        if isinstance(payload, dict):
            split_urls = payload.get(config, payload) if config in payload else payload
    except Exception as exc:
        print(f"[WARN] {task_id} HF API fallback: {exc}", flush=True)

    for split, urls in split_urls.items():
        if not isinstance(urls, list):
            continue
        for idx, url in enumerate(urls):
            fname = f"{split}.parquet" if len(urls) == 1 else f"{split}_{idx:04d}.parquet"
            dest = data_dir / fname
            if dest.exists() and dest.stat().st_size > 1024:
                continue
            curl_download(url, dest, f"{task_id} {fname}", max_time=600)
    return f"{task_id} ready"


def main() -> None:
    jobs = {
        "A1": task_a1,
        "A2": task_a2,
        "A3": task_a3,
        "B1": lambda: download_kaggle("B1", "B1_Fake_Job_Postings", "shivamb/real-or-fake-fake-jobposting-prediction", "fake_job_postings.csv", 300),
        "B2": lambda: download_kaggle("B2", "B2_Wine_Review_Scores", "zynicide/wine-reviews", "winemag-data-130k-v2.csv", 600),
        "B3": lambda: download_kaggle("B3", "B3_Clothing_Review_Ratings", "nicapotato/womens-ecommerce-clothing-reviews", "Womens Clothing E-Commerce Reviews.csv", 300),
        "C1": lambda: download_hf(
            "C1",
            "C1_English_Urdu_Translation",
            "Helsinki-NLP/opus-100",
            "en-ur",
            {
                "train": ["https://huggingface.co/datasets/Helsinki-NLP/opus-100/resolve/main/en-ur/train-00000-of-00001.parquet"],
                "validation": ["https://huggingface.co/datasets/Helsinki-NLP/opus-100/resolve/main/en-ur/validation-00000-of-00001.parquet"],
                "test": ["https://huggingface.co/datasets/Helsinki-NLP/opus-100/resolve/main/en-ur/test-00000-of-00001.parquet"],
            },
        ),
        "C2": lambda: download_hf(
            "C2",
            "C2_News_Summarisation",
            "EdinburghNLP/xsum",
            "default",
            {
                "train": ["https://huggingface.co/datasets/EdinburghNLP/xsum/resolve/refs%2Fconvert%2Fparquet/default/train/0000.parquet"],
                "validation": ["https://huggingface.co/datasets/EdinburghNLP/xsum/resolve/refs%2Fconvert%2Fparquet/default/validation/0000.parquet"],
                "test": ["https://huggingface.co/datasets/EdinburghNLP/xsum/resolve/refs%2Fconvert%2Fparquet/default/test/0000.parquet"],
            },
        ),
        "C3": lambda: download_kaggle("C3", "C3_Image_Captioning", "adityajn105/flickr8k", "captions.txt", 1800),
    }

    failures = []
    print("Starting parallel IPv4 downloads for all 9 datasets...", flush=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        fut_map = {pool.submit(fn): tid for tid, fn in jobs.items()}
        for fut in as_completed(fut_map):
            tid = fut_map[fut]
            try:
                msg = fut.result()
                print(f"==> {msg}", flush=True)
            except Exception as exc:
                print(f"==> [FAILED] {tid}: {exc}", flush=True)
                failures.append(f"{tid}: {exc}")

    print("\n================ FINAL SUMMARY ================", flush=True)
    if failures:
        for f in failures:
            print(f"  FAILED: {f}", flush=True)
        raise SystemExit(1)
    print("ALL 9 DATASETS READY!", flush=True)


if __name__ == "__main__":
    main()
