# Dataset — Task C2: XSum (Extreme Summarisation — BBC News)

- **Source:** Hugging Face Datasets (`EdinburghNLP/xsum`)
- **Official URL:** https://huggingface.co/datasets/EdinburghNLP/xsum
- **Shape:** 226,711 BBC articles with one-sentence abstractive summaries (`train`: 204,045 | `validation`: 11,332 | `test`: 11,334). Task C2 samples 20,000 train / 1,000 validation / 1,000 test with a fixed seed.
- **Licence:** MIT / BBC non-commercial research use
- **Citation:** S. Narayan, S. B. Cohen, and M. Lapata, "Don't Give Me the Details, Just the Summary! Topic-Aware Convolutional Neural Networks for Extreme Summarization," *Proceedings of EMNLP*, pp. 1797–1807, 2018.

## Local Files in `data/`
- `train.parquet`, `validation.parquet`, `test.parquet` — Official XSum splits from Hugging Face Hub (`refs/convert/parquet`).

## How to Download
```bash
pip install datasets
```
```python
from datasets import load_dataset
xsum = load_dataset("EdinburghNLP/xsum")
```
