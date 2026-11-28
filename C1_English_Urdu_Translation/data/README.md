# Dataset — Task C1: OPUS-100 English–Urdu Parallel Corpus

- **Source:** Hugging Face Datasets (`Helsinki-NLP/opus-100`, config `en-ur`)
- **Official URL:** https://huggingface.co/datasets/Helsinki-NLP/opus-100
- **Pretrained Comparison Model:** https://huggingface.co/Helsinki-NLP/opus-mt-en-ur
- **Shape:** ~753,913 training pairs, 2,000 validation pairs, and 2,000 test pairs (`en` -> `ur`)
- **Citation:** B. Zhang, P. Williams, I. Titov, and R. Sennrich, "Improving Massively Multilingual Neural Machine Translation and Zero-Shot Translation," *Proceedings of ACL*, pp. 1628–1639, 2020.

## Local Files in `data/`
- `train.parquet`, `validation.parquet`, `test.parquet` — Official OPUS-100 `en-ur` splits downloaded from Hugging Face Hub.

## How to Download
```bash
pip install datasets
```
```python
from datasets import load_dataset
en_ur = load_dataset("Helsinki-NLP/opus-100", "en-ur")
```
