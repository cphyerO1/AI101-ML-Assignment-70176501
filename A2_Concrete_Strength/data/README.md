# Dataset — Task A2: Concrete Compressive Strength

- **Source:** UCI Machine Learning Repository (ID 165)
- **Official URL:** https://archive.ics.uci.edu/dataset/165/concrete+compressive+strength
- **Shape:** 1,030 samples × 8 numeric input features + 1 numeric target (`Concrete compressive strength` in MPa)
- **Licence:** CC BY 4.0
- **Citation:** I.-C. Yeh, "Modeling of strength of high-performance concrete using artificial neural networks," *Cement and Concrete Research*, vol. 28, no. 12, pp. 1797–1808, 1998.

## Local Files in `data/`
- `concrete_data.csv` — Clean CSV converted from the official UCI dataset (1,030 rows × 9 columns).
- `splits/train_raw.csv` (`824` rows, 80%), `splits/test_raw.csv` (`206` rows, 20%), `splits/train_engineered.csv` (`824` rows × 11 cols), & `splits/test_engineered.csv` (`206` rows × 11 cols) — Exact split files exported automatically by `A2_notebook.ipynb` (`SEED = 42`).
- `Concrete_Data.xls` — Original raw UCI spreadsheet.
- *(Google Colab Note: If `A2_notebook.ipynb` is opened directly on Google Colab where `data/` is empty, Cell 2 automatically downloads the official UCI CSV and exports all `data/splits/*.csv` files.)*

## How to Download
```bash
pip install ucimlrepo
```
```python
from ucimlrepo import fetch_ucirepo
concrete = fetch_ucirepo(id=165)
df = concrete.data.original
df.to_csv("data/concrete_data.csv", index=False)
```
Or download directly from https://archive.ics.uci.edu/static/public/165/concrete+compressive+strength.zip and unzip into `data/`.
