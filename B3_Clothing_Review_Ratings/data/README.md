# Dataset — Task B3: Women's E-Commerce Clothing Reviews

- **Source:** Kaggle (`nicapotato/womens-ecommerce-clothing-reviews`)
- **Official URL:** https://www.kaggle.com/datasets/nicapotato/womens-ecommerce-clothing-reviews
- **Shape:** 23,486 reviews × 11 columns; ordinal target `Rating` (1–5 stars). *(Note: `Recommended IND` must NOT be used as an input feature due to target leakage.)*
- **Licence:** CC0: Public Domain
- **Citation:** N. Brooks (nicapotato), "Women's E-Commerce Clothing Reviews," Kaggle, 2018. https://www.kaggle.com/datasets/nicapotato/womens-ecommerce-clothing-reviews

## Local Files in `data/`
- `Womens Clothing E-Commerce Reviews.csv` — Full clothing reviews dataset (23,486 rows).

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
