# Project Roadmap

**Goal:** predict whether a breast tumor is malignant (M) or benign (B) from cell nuclei measurements, and explain which errors the model makes and why they matter.

**Dataset:** Breast Cancer Wisconsin (Diagnostic), Kaggle `uciml/breast-cancer-wisconsin-data`

**Primary metric:** recall for the malignant class, with precision kept at a reasonable level.

A stage is done when its script runs from start to finish, the findings are in the README and the work is pushed to GitHub.

## Structure

```
breast-cancer-prediction/
├── README.md                  project overview and results
├── PLAN.md                    this roadmap
├── requirements.txt           libraries with versions
├── data/
│   ├── raw/                   original data, never modified
│   └── processed/             cleaned data
├── src/
│   ├── 01_download_data.py
│   ├── 02_clean_data.py
│   ├── 03_eda.py
│   ├── 04_train_models.py
│   └── 05_evaluate_models.py
└── reports/
    └── figures/               saved charts
```

## Stages

### 0. Setup
- [x] Git repository connected to GitHub
- [x] Virtual environment and `.gitignore`

### 1. Problem definition
- [x] Compare the cost of a missed cancer and a false alarm
- [x] Choose the primary metric
- [x] Write the Problem section in the README

### 2. Data download: `01_download_data.py`
- [x] Connect to the Kaggle API
- [ ] Download and unzip the dataset into `data/raw/`
- [ ] Handle a failed request with a clear message
- [ ] Check the dataset license and credit the source in the README
- [ ] Start `requirements.txt`

### 3. Data cleaning: `02_clean_data.py`
- [ ] Check size, data types, missing values and duplicates
- [ ] Look for impossible values, such as an area of 0
- [ ] Remove columns that carry no information
- [ ] Encode the diagnosis (M = 1, B = 0)
- [ ] Save the result to `data/processed/`
- [ ] Write the Dataset section in the README

### 4. Exploratory analysis: `03_eda.py`
- [ ] How balanced are the classes?
- [ ] Which features separate malignant from benign best?
- [ ] Are the `_worst` features more useful than the `_mean` ones?
- [ ] Which features repeat the same information?
- [ ] Save the 3-4 charts that answer these questions and add them to the README

### 5. Modeling: `04_train_models.py`
- [ ] Set aside a stratified test set and leave it untouched until stage 6
- [ ] Baseline: a model that always predicts benign
- [ ] Logistic regression
- [ ] Random forest
- [ ] Compare the models with cross-validation on the training data
- [ ] Prevent data leakage: fit every transformation on training data only

### 6. Evaluation: `05_evaluate_models.py`
- [ ] Choose the decision threshold on the training data, not on the test set
- [ ] Evaluate the final model once on the test set
- [ ] Report recall, precision, F1, ROC AUC and the confusion matrix
- [ ] Look at the missed cancers: what do they have in common?
- [ ] Compare the most important features with the findings from stage 4

### 7. Release
- [ ] Complete the README: results, conclusions, limitations and how to run
- [ ] Clone the repository into a new folder and run everything from scratch
- [ ] Add a repository description and topics on GitHub

### Optional: demo
- [ ] A small Streamlit app that shows a prediction for a chosen sample

## Decision Log

| Decision | Reason |
|---|---|
| Recall is the primary metric | A missed cancer is far more harmful than a false alarm |
| Malignant is the positive class (1) | It is the condition the model has to detect |
| Raw data is never modified | Every result can be reproduced from the original file |
| Data is downloaded with `requests` | One simple request is enough, so no extra library is needed |
