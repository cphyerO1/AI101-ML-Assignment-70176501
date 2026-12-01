# Dataset — Task C1: OPUS-100 English–Urdu Parallel Corpus

- **Source:** Hugging Face Datasets (`Helsinki-NLP/opus-100`, config `en-ur`)
- **Official URL:** https://huggingface.co/datasets/Helsinki-NLP/opus-100
- **Pretrained Comparison Model:** https://huggingface.co/Helsinki-NLP/opus-mt-en-ur
- **Shape:** ~753,913 training pairs, 2,000 validation pairs, and 2,000 test pairs (`en` -> `ur`)
- **Citation:** B. Zhang, P. Williams, I. Titov, and R. Sennrich, "Improving Massively Multilingual Neural Machine Translation and Zero-Shot Translation," *Proceedings of ACL*, pp. 1628–1639, 2020.

## Local Files in `data/`
- `train.parquet`, `validation.parquet`, `test.parquet` — Official OPUS-100 `en-ur` splits downloaded from Hugging Face Hub (`753,913` raw train / `2,000` val / `2,000` test).
- `splits/train_80k.csv` (`80,000` cleaned training pairs sampled with `SEED = 42` from `431,215` pairs passing all 5 Task C1 cleaning filters), `splits/val_2000.csv` (`2,000` official validation pairs), & `splits/test_2000.csv` (`2,000` official test pairs).
- *(Google Colab Note: Opening `C1_notebook.ipynb` directly on Google Colab T4 GPU automatically fetches `Helsinki-NLP/opus-100` (`en-ur`), reproduces the exact `SEED = 42` 5-filter cleaning and `80,000`-pair training split, trains Bi-GRU + Bahdanau Attention, evaluates Greedy vs. Beam `k=4` and pretrained `Helsinki-NLP/opus-mt-en-ur`, and bundles all figures + metrics into `C1_colab_results.zip`.)*

## How to Download
```bash
pip install datasets
```
```python
from datasets import load_dataset
en_ur = load_dataset("Helsinki-NLP/opus-100", "en-ur")
```
