# Dataset — Task A3: Dry Bean Dataset

- **Source:** UCI Machine Learning Repository (ID 602)
- **Official URL:** https://archive.ics.uci.edu/dataset/602/dry+bean+dataset
- **Shape:** 13,611 samples × 16 numeric shape/dimensional features; 7 class labels (`Class`: Barbunya, Bombay, Cali, Dermason, Horoz, Seker, Sira)
- **Licence:** CC BY 4.0
- **Citation:** M. Koklu and I. A. Ozkan, "Multiclass classification of dry beans using computer vision and machine learning techniques," *Computers and Electronics in Agriculture*, vol. 174, p. 105507, 2020.

## Local Files in `data/`
- `dry_bean.csv` — Clean CSV converted from the official UCI dataset (13,611 rows × 17 columns).
- `DryBeanDataset/` — Original raw `.xlsx` / `.arff` files from UCI.

## How to Download
```bash
pip install ucimlrepo
```
```python
from ucimlrepo import fetch_ucirepo
beans = fetch_ucirepo(id=602)
df = beans.data.original
df.to_csv("data/dry_bean.csv", index=False)
```
Or download directly from https://archive.ics.uci.edu/static/public/602/dry+bean+dataset.zip and unzip into `data/`.
