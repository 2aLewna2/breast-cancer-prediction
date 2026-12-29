# Breast Cancer Prediction Model 
Machine learning model that classifies breast tumors as malignant or benign based on cell nuclei measurements.

## Problem
There are two main types of breast tumors - malignant and benign, the former being the aggressive and potentially fatal one, while the latter being the non-cancerous one. This model predicts the likelihood of having one of those based on 30 different features and measurements regarding cell samples gathered from FNA biopsy.

There is, however, one paramount aspect regarding model errors, since this is a medical-related project. Model errors can be summarized in a confusion matrix, which counts true positives, false positives, false negatives and true negatives. From these we calculate two key metrics: recall and precision. Recall measures the fraction of patients with malignant tumor that the model actually detected. On the other hand precision measures the fraction of patients flagged as malignant who actually have a malignant tumor.

This is the key point. Despite the fact that both of these metrics are crucial, only one of them may be directly responsible for missing cancerous breast tumors - and that is recall. The model may have very high precision, and still detect only a small fraction of all malignant patients, since precision is only dependent on true positives and false positives. In other, more pragmatic, words -  a false positive may lead to higher stress levels or potential medical bills, but all in all - the patient is in no immediate danger. On the other hand, a false negative may directly lead to uncontrollable growth of the tumor, until it is too late to react. 

That is why the goal is to maximize recall, while simultaneously keeping precision on reasonable levels.

## Dataset
The project uses the [Breast Cancer Wisconsin (Diagnostic)](https://www.kaggle.com/datasets/uciml/breast-cancer-wisconsin-data) dataset from Kaggle, licensed under CC BY-NC-SA 4.0.

- **569 patients:** 357 benign (63%) and 212 malignant (37%)
- **30 numeric features** describing cell nuclei in FNA biopsy images
- **Target:** `diagnosis` (M = malignant, B = benign)


