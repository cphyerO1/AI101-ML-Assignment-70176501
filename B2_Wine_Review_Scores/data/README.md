# Dataset — Task B2: Wine Reviews (WineEnthusiast)

- **Source:** Kaggle (`zynicide/wine-reviews`)
- **Official URL:** https://www.kaggle.com/datasets/zynicide/wine-reviews
- **Shape:** 129,971 reviews × 14 columns (`winemag-data-130k-v2.csv`); numeric target `points` (80–100)
- **Licence:** CC BY-NC-SA 4.0
- **Citation:** Zackthoutt (zynicide), "Wine Reviews," Kaggle, 2017. https://www.kaggle.com/datasets/zynicide/wine-reviews

## Local Files in `data/`
- `winemag-data-130k-v2.csv` — Primary dataset file required by Task B2 (~130k reviews).

## How to Download
Option 1 — Kaggle CLI:
```bash
kaggle datasets download -d zynicide/wine-reviews --unzip -p data/
```
Option 2 — `kagglehub` in Python:
```python
import kagglehub
path = kagglehub.dataset_download("zynicide/wine-reviews")
```
