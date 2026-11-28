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
