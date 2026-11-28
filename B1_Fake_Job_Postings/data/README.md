# Dataset — Task B1: Real or Fake Job Posting Prediction (EMSCAD)

- **Source:** Kaggle (`shivamb/real-or-fake-fake-jobposting-prediction`) / Employment Scam Aegean Dataset (EMSCAD)
- **Official URL:** https://www.kaggle.com/datasets/shivamb/real-or-fake-fake-jobposting-prediction
- **Shape:** 17,880 job postings × 18 columns (17 inputs + binary target `fraudulent`, with 866 fraudulent postings ≈ 4.84%)
- **Licence:** CC0: Public Domain
- **Citation:** S. Vidros, C. Kolias, G. Kambourakis, and L. Akoglu, "Automatic detection of online recruitment frauds: Characteristics, methods, and a public dataset," *Future Internet*, vol. 9, no. 1, p. 6, 2017.

## Local Files in `data/`
- `fake_job_postings.csv` — Full EMSCAD dataset (17,880 rows).

## How to Download
Option 1 — Kaggle CLI:
```bash
kaggle datasets download -d shivamb/real-or-fake-fake-jobposting-prediction --unzip -p data/
```
Option 2 — `kagglehub` in Python:
```python
import kagglehub
path = kagglehub.dataset_download("shivamb/real-or-fake-fake-jobposting-prediction")
```
