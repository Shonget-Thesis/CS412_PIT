# Step 16 – Grid search, training and cross-validation

*Notebook: cell 42 · Task: Task 4 – ML-Based Sentiment Analysis*

## Code

```python
fitted, test_preds, cv_scores, report = {}, {}, {}, []
test_preds["Majority baseline"] = DummyClassifier(strategy="most_frequent").fit(
    train["processed_text"], train["label"]).predict(test["processed_text"])

for name, (pipe, grid) in models.items():
    search = GridSearchCV(pipe, grid, scoring="f1_macro", cv=cv, n_jobs=-1).fit(train["processed_text"], train["label"])
    fitted[name] = search.best_estimator_
    test_preds[name] = fitted[name].predict(test["processed_text"])
    cv_scores[name] = scores(y, cross_val_predict(fitted[name], X, y, cv=cv))
    text = (f"{name.upper()}  best params: {search.best_params_}\n"
            + classification_report(test["label"], test_preds[name], labels=LABELS, digits=3, zero_division=0))
    report.append(text)
    print(text)
```

## Pseudocode (plain English)

```text
SET fitted = empty dictionary       (the trained models)
SET test_preds = empty dictionary   (predictions on the test set)
SET cv_scores = empty dictionary    (scores on all 500)
SET report = empty list             (text reports)

SET test_preds["Majority baseline"] =
    TRAIN a DummyClassifier that always predicts the most common label,
    then PREDICT the test comments with it


FOR EACH name, (pipe, grid) in models:

    SET search = GridSearchCV(pipe, grid, scored by macro F1, using cv)
    TRAIN search on the train comments
        (it tries every setting in grid with 5-fold CV,
         then retrains the best one on all 400 train comments)

    SET fitted[name] = the best trained model
    SET test_preds[name] = fitted[name]'s predictions on the test comments

    SET cv_scores[name] = scores(y, cross_val_predict(fitted[name], X, y, cv))
        (each of the 500 comments is predicted by a model that did not see it)

    SET text = name + the best settings + the classification report
               (precision, recall, F1 for each label on the test set)
    ADD text to report
    DISPLAY text

END FOR
```

## What it does
**This is the core model training.** For each model it tunes the hyper-parameter, trains, predicts on the test set and runs cross-validation. It also creates a "dumb" baseline to compare against.

## Line by line
| Code | Meaning |
|---|---|
| `DummyClassifier(strategy="most_frequent")` | **Baseline**: always predicts the most common class ("negative"). A real model must beat this. |
| `GridSearchCV(pipe, grid, scoring="f1_macro", cv=cv)` | Tries every value in the grid (e.g. C = 0.3, 1, 3, 10). Each is scored by 5-fold CV **on the training set only**, using macro F1. |
| `.fit(train["processed_text"], train["label"])` | Runs the search, then re-trains the best setting on all 400 training comments. |
| `search.best_estimator_` | The trained pipeline with the best setting (LR: **C = 1**; NB: **alpha = 0.05**). |
| `.predict(test["processed_text"])` | Predicts the 100 **held-out test** comments it has never seen. |
| `cross_val_predict(fitted[name], X, y, cv=cv)` | Robustness check: 5-fold CV on all 500 comments. Each comment is predicted once by a model that **did not see it** during training. |
| `classification_report(...)` | Per-class precision/recall/F1 table. |

## Possible teacher questions
- **Why tune only on the training set?** If the test set were used for tuning, the test score would be over-optimistic (data leakage). The test set stays untouched until the final evaluation.
- **Why both a test set and cross-validation?** 100 test comments is small (only 7 positives!). CV on all 500 gives a more stable estimate.
- **What is GridSearchCV?** Automatic hyper-parameter tuning: try all combinations, keep the one with the best cross-validated score.
