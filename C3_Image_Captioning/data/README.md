# Dataset — Task C3: Flickr8k Image Captioning Dataset

- **Source:** Kaggle (`adityajn105/flickr8k`)
- **Official URL:** https://www.kaggle.com/datasets/adityajn105/flickr8k
- **Shape:** 8,091 images (`Images/*.jpg`) × 5 human-annotated captions each (`captions.txt`, 40,455 captions total). Split **by image** into 6,000 train / 1,000 validation / 1,091 test.
- **Citation:** M. Hodosh, P. Young, and J. Hockenmaier, "Framing Image Description as a Ranking Task: Data, Models and Evaluation Metrics," *Journal of Artificial Intelligence Research*, vol. 47, pp. 853–899, 2013.

## Local Files in `data/`
- `Images/` — 8,091 JPEG images.
- `captions.txt` — Image filename and caption pairs (40,455 captions).

## How to Download
Option 1 — Kaggle CLI:
```bash
kaggle datasets download -d adityajn105/flickr8k --unzip -p data/
```
Option 2 — `kagglehub` in Python:
```python
import kagglehub
path = kagglehub.dataset_download("adityajn105/flickr8k")
```
