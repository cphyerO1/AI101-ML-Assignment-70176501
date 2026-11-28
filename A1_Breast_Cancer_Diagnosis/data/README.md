# Dataset — Task A1: Breast Cancer Wisconsin (Diagnostic)

- **Source:** UCI Machine Learning Repository (ID 17) / `scikit-learn` built-in dataset
- **Official URL:** https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic
- **Shape:** 569 samples × 30 numeric features; binary target (`M` = malignant [212], `B` = benign [357])
- **Licence:** CC BY 4.0
- **Citation:** W. N. Street, W. H. Wolberg, and O. L. Mangasarian, "Nuclear feature extraction for breast tumor diagnosis," *IS&T/SPIE International Symposium on Electronic Imaging: Science and Technology*, vol. 1905, pp. 861–870, 1993.

## Local Files in `data/`
- `breast_cancer_wisconsin.csv` — Clean CSV with all 30 numeric features and target labels (`diagnosis`: `M` / `B`, `target_malignant`: `1` / `0`).
- `wdbc.data` & `wdbc.names` — Original raw UCI files.

## How to Download
Option 1 — Using `scikit-learn` (no internet required once installed):
```python
from sklearn.datasets import load_breast_cancer
data = load_breast_cancer(as_frame=True)
```

Option 2 — Using `ucimlrepo`:
```bash
pip install ucimlrepo
```
```python
from ucimlrepo import fetch_ucirepo
bc = fetch_ucirepo(id=17)
```
