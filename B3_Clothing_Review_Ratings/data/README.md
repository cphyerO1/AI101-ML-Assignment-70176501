# Dataset — Task B3: Women's E-Commerce Clothing Reviews

- **Source:** Kaggle (`nicapotato/womens-ecommerce-clothing-reviews`)
- **Official URL:** https://www.kaggle.com/datasets/nicapotato/womens-ecommerce-clothing-reviews
- **Shape:** 23,486 reviews × 11 columns; ordinal target `Rating` (1–5 stars). *(Note: `Recommended IND` must NOT be used as an input feature due to target leakage.)*
- **Licence:** CC0: Public Domain
- **Citation:** N. Brooks (nicapotato), "Women's E-Commerce Clothing Reviews," Kaggle, 2018. https://www.kaggle.com/datasets/nicapotato/womens-ecommerce-clothing-reviews

## Local Files in `data/`
- `Womens Clothing E-Commerce Reviews.csv` — Full clothing reviews dataset (23,486 raw rows; 22,641 non-empty text reviews after cleaning; `Recommended IND` strictly excluded per target-leakage rule).
- `splits/train.csv` (`15,848` rows, 70%), `splits/val.csv` (`3,396` rows, 15%), & `splits/test.csv` (`3,397` rows, 15%) — Exact stratified split files exported automatically by `B3_notebook.ipynb` (`SEED = 42`).
- *(Google Colab Note: If `B3_notebook.ipynb` is opened directly on Google Colab where `data/` is empty, Cell 2 automatically downloads the dataset, drops `Recommended IND` and empty text rows, and exports `data/splits/{train,val,test}.csv`.)*

## How to Download
Option 1 — Kaggle CLI:
```bash
kaggle datasets download -d nicapotato/womens-ecommerce-clothing-reviews --unzip -p data/
```
Option 2 — `kagglehub` in Python:
```python
import kagglehub
path = kagglehub.dataset_download("nicapotato/womens-ecommerce-clothing-reviews")
```
