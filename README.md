# AI-101 Machine Learning Assignment — Three Data Modalities

| Field | Details |
| :--- | :--- |
| **Student Name** | Muhammad Qasim |
| **Roll Number** | `70176501` |
| **Section** | C |
| **Course** | Introduction to Artificial Intelligence (`AI-101`) — Fall 2026 |
| **Instructor** | Dr. Muhammad Awais, Department of Intelligent Systems, The University of Lahore |
| **Repository** | https://github.com/cphyerO1/AI101-ML-Assignment-70176501 |

---

## Tasks Attempted

### Graded Tasks (One per Pool — 30 Marks)
| Pool | Task ID | Task Title | Notebook | Two-Page IEEE Report | Dataset Docs |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Pool A (Numerical)** | **A1** | Breast Cancer Diagnosis | [`A1_notebook.ipynb`](A1_Breast_Cancer_Diagnosis/A1_notebook.ipynb) | [`70176501_A1_Report.pdf`](A1_Breast_Cancer_Diagnosis/report/70176501_A1_Report.pdf) | [`data/README.md`](A1_Breast_Cancer_Diagnosis/data/README.md) |
| **Pool B (Numerical + Text)** | **B1** | Fraudulent Job Postings | [`B1_notebook.ipynb`](B1_Fake_Job_Postings/B1_notebook.ipynb) | [`70176501_B1_Report.pdf`](B1_Fake_Job_Postings/report/70176501_B1_Report.pdf) | [`data/README.md`](B1_Fake_Job_Postings/data/README.md) |
| **Pool C (Sequence-to-Sequence)** | **C2** | BBC News Summarisation (XSum) | [`C2_notebook.ipynb`](C2_News_Summarisation/C2_notebook.ipynb) | [`70176501_C2_Report.pdf`](C2_News_Summarisation/report/70176501_C2_Report.pdf) | [`data/README.md`](C2_News_Summarisation/data/README.md) |

### Bonus Tasks (Remaining Six Tasks — +5 Bonus Marks)
| Pool | Task ID | Task Title | Notebook | Two-Page IEEE Report | Dataset Docs |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Pool A** | **A2** | Concrete Compressive Strength | [`A2_notebook.ipynb`](A2_Concrete_Strength/A2_notebook.ipynb) | [`70176501_A2_Report.pdf`](A2_Concrete_Strength/report/70176501_A2_Report.pdf) | [`data/README.md`](A2_Concrete_Strength/data/README.md) |
| **Pool A** | **A3** | Dry Bean Variety Recognition | [`A3_notebook.ipynb`](A3_Dry_Bean_Varieties/A3_notebook.ipynb) | [`70176501_A3_Report.pdf`](A3_Dry_Bean_Varieties/report/70176501_A3_Report.pdf) | [`data/README.md`](A3_Dry_Bean_Varieties/data/README.md) |
| **Pool B** | **B2** | Wine Critic Score Prediction | [`B2_notebook.ipynb`](B2_Wine_Review_Scores/B2_notebook.ipynb) | [`70176501_B2_Report.pdf`](B2_Wine_Review_Scores/report/70176501_B2_Report.pdf) | [`data/README.md`](B2_Wine_Review_Scores/data/README.md) |
| **Pool B** | **B3** | Clothing Review Star Ratings | [`B3_notebook.ipynb`](B3_Clothing_Review_Ratings/B3_notebook.ipynb) | [`70176501_B3_Report.pdf`](B3_Clothing_Review_Ratings/report/70176501_B3_Report.pdf) | [`data/README.md`](B3_Clothing_Review_Ratings/data/README.md) |
| **Pool C** | **C1** | English-to-Urdu Translation | [`C1_notebook.ipynb`](C1_English_Urdu_Translation/C1_notebook.ipynb) | [`70176501_C1_Report.pdf`](C1_English_Urdu_Translation/report/70176501_C1_Report.pdf) | [`data/README.md`](C1_English_Urdu_Translation/data/README.md) |
| **Pool C** | **C3** | Flickr8k Image Captioning | [`C3_notebook.ipynb`](C3_Image_Captioning/C3_notebook.ipynb) | [`70176501_C3_Report.pdf`](C3_Image_Captioning/report/70176501_C3_Report.pdf) | [`data/README.md`](C3_Image_Captioning/data/README.md) |

---

## Summary of Held-Out Test Performance Across All Nine Tasks (`SEED = 42`)

| Task ID | Modality & Dataset | Best Evaluated Model | Primary Held-Out Test Metrics |
| :---: | :--- | :--- | :--- |
| **A1** *(Graded)* | Numerical — UCI Breast Cancer (`n = 569`) | Tuned Logistic Regression (`C=0.1, balanced`) | **Recall = 0.9762**, **F1 = 0.9880**, **ROC-AUC = 0.9977**, Acc = 99.12% ($\tau=0.20 \rightarrow 1.000$ Recall) |
| **A2** *(Bonus)* | Numerical — UCI Concrete (`n = 1,030`) | Tuned Gradient Boosting (`300t, d=4, lr=0.1`) | **RMSE = 4.0409 MPa**, **MAE = 2.7076 MPa**, **$R^2 = 0.9366$** |
| **A3** *(Bonus)* | Numerical — UCI Dry Bean (`n = 13,611`) | Tuned RBF SVM (`C=25, gamma=0.1`) | **Macro-F1 = 0.9395**, Accuracy = 92.90%, Weighted-F1 = 0.9291 (`PCA k=8` keeps 100% Macro-F1) |
| **B1** *(Graded)* | Mixed — EMSCAD Fake Jobs (`n = 17,880`) | LightGBM (`300t, 63L, balanced`, $\tau^*=0.29$) | **Fraud F1 = 0.8870**, **PR-AUC = 0.9529**, Precision = 0.9725 (`FP = 3`), Recall = 0.8154 |
| **B2** *(Bonus)* | Mixed — WineEnthusiast (`n = 119,988` dedup.) | LightGBM (`280t, 63L`) & Ridge ($\alpha=3.0$) | **MAE = 1.0998 pts**, **RMSE = 1.4174 pts**, **$R^2 = 0.7899$** (`9,983` exact duplicates removed pre-split) |
| **B3** *(Bonus)* | Mixed — Clothing Reviews (`n = 22,641`) | Balanced Multinomial LogReg (`C=1.0`) | 5-Class **Macro-F1 = 0.4879**, **Ordinal MAE = 0.4466 stars**; 3-Class **Acc = 82.07%, Macro-F1 = 0.6572** |
| **C1** *(Bonus)* | Seq2Seq — OPUS-100 `en-ur` (`80k / 2k / 2k`) | Bi-GRU + Bahdanau ($k=4$) vs. `MarianMT` | Model 1 Beam-4: **3.65 sacreBLEU / 16.86 chrF** (`-17.7%` loops); `MarianMT`: **25.60 BLEU / 45.64 chrF** |
| **C2** *(Graded)* | Seq2Seq — BBC `XSum` (`20k / 1k / 1k`) | 3-Epoch Fine-Tuned `t5-small` (`k=4, no_rep=3`) | **ROUGE-1 = 30.89**, **ROUGE-2 = 9.45**, **ROUGE-L = 23.84** (vs. `Lead-1` `16.15 / 1.53 / 11.88`) |
| **C3** *(Bonus)* | Seq2Seq — `Flickr8k` (`6,000 / 1,000 / 1,091` imgs) | `ResNet-50` + Spatial Attention (`Show, Attend & Tell`) | 5-Ref **BLEU-1 = 62.10%**, **BLEU-2 = 44.70%**, **BLEU-3 = 31.78%**, **BLEU-4 = 22.21%** (Beam $k=5$) |

---

## How to Reproduce & Run the Code

### 1. Clone the Repository & Install Dependencies
```bash
git clone https://github.com/cphyerO1/AI101-ML-Assignment-70176501.git
cd AI101-ML-Assignment-70176501
pip install -r requirements.txt
```

### 2. Download Datasets Locally
In accordance with the assignment guidelines, raw dataset files and model weights (`> 50 MB`) are excluded from Git tracking via `.gitignore`. You can automatically download and verify all 9 datasets into their respective `<Task>/data/` folders by running:

```bash
python scripts/download_datasets.py
python scripts/verify_datasets.py
```

Each task folder also includes its own `data/README.md` with manual download commands and dataset citations.

### 3. Run the Notebooks
Open any `<Task>/<TaskID>_notebook.ipynb` in Jupyter Lab / VS Code (Pools A & B run on CPU; Pool C sequence-to-sequence tasks are configured for GPU / Google Colab / Kaggle T4 GPU) and run all cells from top to bottom. Fixed random seeds (`SEED = 42`) are set across NumPy, `scikit-learn`, and PyTorch for full reproducibility.
