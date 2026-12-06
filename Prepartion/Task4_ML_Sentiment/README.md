# Task 4 – ML-Based Sentiment Analysis
**Goal:** train supervised models (**TF-IDF + Logistic Regression** and **TF-IDF + Multinomial Naive Bayes**) on 500 manually labelled comments, then evaluate them with accuracy, precision, recall, F1 and confusion matrices, against the lexicons on the same data.

**This is the main model-processing part of the project.** Script version: `build_models()` and `task4_ml()` in `sentiment_analysis.py`.

**Outputs:** `outputs/ml_results.txt`, `outputs/confusion_matrix.png`, `outputs/charts/confusion_matrices_all_methods.png`.

## Files in this folder

| File | Notebook | Content |
|---|---|---|
| [01_Load_Ground_Truth.md](01_Load_Ground_Truth.md) | cell 40 | Step 15 – Load the manually labelled comments |
| [02_Split_and_Model_Setup.md](02_Split_and_Model_Setup.md) | cell 42 | Step 16 – Train/test split, TF-IDF and the two models |
| [03_scores.md](03_scores.md) | cell 42 | Step 16 – `scores()` |
| [04_Training_Loop.md](04_Training_Loop.md) | cell 42 | Step 16 – Grid search, training and cross-validation |
| [05_Evaluation_Tables.md](05_Evaluation_Tables.md) | cell 44 | Step 17 – Compare all methods and save results |
| [06_All_Confusion_Matrices.md](06_All_Confusion_Matrices.md) | cell 45 | Step 17 – Confusion matrices for every method |
| [07_Top_Words.md](07_Top_Words.md) | cell 46 | Step 17 – What did Logistic Regression learn? |
