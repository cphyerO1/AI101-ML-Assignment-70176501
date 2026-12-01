# Dataset — Task B2: Wine Reviews (WineEnthusiast)

- **Source:** Kaggle (`zynicide/wine-reviews`)
- **Official URL:** https://www.kaggle.com/datasets/zynicide/wine-reviews
- **Shape:** 129,971 reviews × 14 columns (`winemag-data-130k-v2.csv`); numeric target `points` (80–100)
- **Licence:** CC BY-NC-SA 4.0
- **Citation:** Zackthoutt (zynicide), "Wine Reviews," Kaggle, 2017. https://www.kaggle.com/datasets/zynicide/wine-reviews

## Local Files in `data/`
- `winemag-data-130k-v2.csv` — Primary dataset file required by Task B2 (129,971 raw reviews; 119,988 unique reviews after removing 9,983 exact duplicate reviews prior to splitting).
- `splits/train.csv` (`95,990` rows, 80%), `splits/val.csv` (`11,999` rows, 10%), & `splits/test.csv` (`11,999` rows, 10%) — Exact post-deduplication split files exported automatically by `B2_notebook.ipynb` (`SEED = 42`).
- *(Google Colab Note: If `B2_notebook.ipynb` is opened directly on Google Colab where `data/` is empty, Cell 2 automatically downloads `winemag-data-130k-v2.csv`, removes exact duplicates first, and exports `data/splits/{train,val,test}.csv`.)*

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
