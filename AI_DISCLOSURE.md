# AI Use Disclosure — AI-101 Machine Learning Assignment

**Student Name:** Muhammad Qasim  
**Roll Number:** `70176501`  
**Section:** C  

---

## Task A1 — Breast Cancer Diagnosis from Cell-Nucleus Measurements

I used **Google Gemini (Antigravity IDE Assistant)** for structuring `scikit-learn` pipeline boilerplate, plotting code, and formatting the IEEE two-column report layout. The following parts were generated or substantially assisted by AI:
- Repository download/verification utilities (`scripts/download_datasets.py`, `scripts/verify_datasets.py`) and `data/README.md`.
- Boilerplate code for `Pipeline` / `GridSearchCV` evaluation, Matplotlib/Seaborn subplots in `A1_notebook.ipynb`, and two-column LaTeX/PDF formatting in `A1_Breast_Cancer_Diagnosis/report/`.

I verified this content by running `A1_notebook.ipynb` end-to-end, checking leakage prevention against `scikit-learn` documentation and AI-101 course slides, and cross-checking every reported metric, table, and figure against the saved notebook outputs. All experiments, results and analysis in this report were produced and checked by me, and I take full responsibility for this work.

---

## Task A2 — Predicting Concrete Compressive Strength

I used **Google Gemini (Antigravity IDE Assistant)** for structuring `scikit-learn` regression pipelines, plotting code, and formatting the two-column IEEE report layout. The following parts were generated or substantially assisted by AI:
- Pipeline and `GridSearchCV` comparison boilerplate across raw and engineered feature sets in `A2_notebook.ipynb`, diagnostic Matplotlib subplots, and two-column LaTeX/PDF formatting in `A2_Concrete_Strength/report/`.

I verified this content by running `A2_notebook.ipynb` end-to-end, confirming zero data leakage against `scikit-learn` documentation and course lecture notes, and checking every reported metric (`MAE`, `RMSE`, `R2`, and CV scores) against notebook outputs. All experiments, results and analysis in this report were produced and checked by me, and I take full responsibility for this work.

---

## Task A3 — Dry Bean Variety Recognition from Shape Features

I used **Google Gemini (Antigravity IDE Assistant)** for structuring `scikit-learn` multi-class pipelines, PCA/boxplot visualisation code, and formatting the two-column IEEE report layout. The following parts were generated or substantially assisted by AI:
- Validation-set hyperparameter search loops, `PCA` dimensionality evaluation, and Matplotlib/Seaborn plotting cells in `A3_notebook.ipynb`, plus two-column LaTeX/PDF formatting in `A3_Dry_Bean_Varieties/report/`.

I verified this content by executing `A3_notebook.ipynb` end-to-end, confirming train-only fitting of `StandardScaler` and `PCA` against `scikit-learn` documentation, and cross-checking every reported multi-class metric and confusion count. All experiments, results and analysis in this report were produced and checked by me, and I take full responsibility for this work.


---

## Task B1 — Detecting Fraudulent Job Postings

I used **Google Gemini (Antigravity IDE Assistant)** for structuring `ColumnTransformer` + `TfidfVectorizer` multi-modal pipelines, Matplotlib/Seaborn subplots, and formatting the two-column IEEE report layout. The following parts were generated or substantially assisted by AI:
- Leakage-free `ColumnTransformer` combining structured missingness/categorical features with 20k uni-/bi-gram `TfidfVectorizer`, validation threshold optimisation, and 3-way modality ablation in `B1_notebook.ipynb`, plus two-column LaTeX/PDF formatting in `B1_Fake_Job_Postings/report/`.

I verified this content by executing `B1_notebook.ipynb` end-to-end (`SEED = 42`), confirming train-only fitting of all imputers, scalers, encoders, and TF-IDF vocabularies, and cross-checking every reported metric (`Precision`, `Recall`, `Fraud F1`, `PR-AUC`, `ROC-AUC`, and false positives) against saved notebook outputs. All experiments, results and analysis in this report were produced and checked by me, and I take full responsibility for this work.


---

## Task B2 — Predicting Wine Critic Scores from Tasting Notes and Metadata

I used **Google Gemini (Antigravity IDE Assistant)** for structuring `ColumnTransformer` + `TfidfVectorizer` multi-modal regression pipelines, 6-panel Matplotlib/Seaborn subplots, and formatting the two-column IEEE report layout. The following parts were generated or substantially assisted by AI:
- Pre-split exact de-duplication, `ColumnTransformer` fusing `log(price)`, missing-price flags, and top-$N$ `OneHotEncoder` metadata with 20k uni-/bi-gram `TfidfVectorizer` features, per-band MAE analysis, and leakage experiment cells in `B2_notebook.ipynb`, plus two-column LaTeX/PDF formatting in `B2_Wine_Review_Scores/report/`.

I verified this content by executing `B2_notebook.ipynb` end-to-end (`SEED = 42`), confirming train-only fitting of all imputers, scalers, encoders, and TF-IDF vocabularies, and cross-checking every reported metric (`MAE`, `RMSE`, `R2`, band errors, and Ridge word weights) against saved notebook outputs. All experiments, results and analysis in this report were produced and checked by me, and I take full responsibility for this work.


---

## Task B3 — Predicting Star Ratings of E-Commerce Clothing Reviews

I used **Google Gemini (Antigravity IDE Assistant)** for structuring `ColumnTransformer` + `TfidfVectorizer` multi-class pipelines, Matplotlib/Seaborn confusion-matrix and ablation subplots, and formatting the two-column IEEE report layout. The following parts were generated or substantially assisted by AI:
- Target-leakage verification (`Recommended IND` exclusion), 5-class class-weighting comparisons, 3-way modality ablation, and 3-class sentiment re-framing cells in `B3_notebook.ipynb`, plus two-column LaTeX/PDF formatting in `B3_Clothing_Review_Ratings/report/`.

I verified this content by executing `B3_notebook.ipynb` end-to-end (`SEED = 42`), confirming train-only fitting of all imputers, scalers, encoders, and TF-IDF vocabularies, and cross-checking every reported metric (`Accuracy`, `Macro-F1`, `Weighted-F1`, per-class recall, `Ordinal MAE`, and confusion counts) against saved notebook outputs. All experiments, results and analysis in this report were produced and checked by me, and I take full responsibility for this work.


---

## Task C1 — Translating English Sentences into Urdu

I used **Google Gemini (Antigravity IDE Assistant)** for structuring PyTorch sequence-to-sequence `BahdanauAttention` boilerplate, Google Colab checkpoint/result packaging, and formatting the two-column IEEE report layout. The following parts were generated or substantially assisted by AI:
- Five-stage `OPUS-100` (`en-ur`) cleaning cascade, train-only `SentencePiece` BPE (`8,000` vocab) tokenisation, `2`-layer Bidirectional GRU + Additive Bahdanau Attention training loop (`FP16` mixed precision), Greedy ($k=1$) vs. Beam Search ($k=4$) decoding, and `Helsinki-NLP/opus-mt-en-ur` (`MarianMT`) evaluation cells in `C1_notebook.ipynb`, plus two-column LaTeX/PDF formatting in `C1_English_Urdu_Translation/report/`.

I verified this content by executing `C1_notebook.ipynb` end-to-end on a **Google Colab Tesla T4 GPU** (`SEED = 42`), confirming zero validation/test vocabulary leakage, and cross-checking every reported metric (`sacreBLEU`, `chrF`, validation loss curves, length-bucket scores, attention heatmaps, and ten example translations) against saved notebook outputs. All experiments, results and analysis in this report were produced and checked by me, and I take full responsibility for this work.


---

## Task C2 — Abstractive Summarisation of BBC News Articles

I used **Google Gemini (Antigravity IDE Assistant)** for structuring PyTorch `Bi-GRU + BahdanauAttention` and `t5-small` fine-tuning loops, `ROUGE` evaluation and truncation-cost plotting cells, and formatting the two-column IEEE report layout. The following parts were generated or substantially assisted by AI:
- Fixed-seed `EdinburghNLP/xsum` (`20k / 1k / 1k`) sampling, novel-bigram analysis, train-only `SentencePiece` BPE (`8,000` vocab), `Seq2SeqSummariser` (`400 -> 40` tokens) and 3-epoch `google-t5/t5-small` fine-tuning (`no_repeat_ngram_size = 3`), and diagnostic subplots in `C2_notebook.ipynb`, plus two-column LaTeX/PDF formatting in `C2_News_Summarisation/report/`.

I verified this content by executing `C2_notebook.ipynb` end-to-end on a **Google Colab Tesla T4 GPU** (`SEED = 42`), manually reading 20 `Model 2` test summaries against their full source BBC articles to count factual hallucinations (`12 / 20`), and cross-checking every reported metric (`ROUGE-1/2/L`, generated lengths, loss curves, and repetition rates) against saved notebook outputs. All experiments, results and analysis in this report were produced and checked by me, and I take full responsibility for this work.


---

## Task C3 — Image Captioning with a CNN Encoder and an LSTM Decoder

I used **Google Gemini (Antigravity IDE Assistant)** for structuring PyTorch `Merge` and `Show, Attend and Tell` spatial-attention modules, multi-reference `NLTK` BLEU evaluation, and formatting the two-column IEEE report layout. The following parts were generated or substantially assisted by AI:
- Leak-free split-by-image logic, `min_freq = 5` vocabulary pruning, frozen ImageNet `ResNet-50` feature caching, `MergeCaptioner` and `SpatialAttentionCaptioner` training loops, Greedy vs. Beam Search ($k=3, 5$) decoding, and visual grid plotting in `C3_notebook.ipynb`, plus two-column LaTeX/PDF formatting in `C3_Image_Captioning/report/`.

I verified this content by executing `C3_notebook.ipynb` end-to-end on a **Google Colab Tesla T4 GPU** (`SEED = 42`), confirming zero cross-split image leakage, and cross-checking every reported metric (`BLEU-1..4`, distinct-word counts, validation loss curves, and error counts) against saved notebook outputs. All experiments, results and analysis in this report were produced and checked by me, and I take full responsibility for this work.
