# Step 17 – Compare all methods and save results

*Notebook: cell 44 · Task: Task 4 – ML-Based Sentiment Analysis*

## Code

```python
for m, col in [("VADER", "vader_label"), ("TextBlob", "textblob_label"),
               ("AFINN", "afinn_label"), ("Lexicon majority vote", "lexicon_majority")]:
    test_preds[m] = test[col].values
    cv_scores[m] = scores(y, data[col])

test_table = pd.DataFrame({m: scores(test["label"], p) for m, p in test_preds.items()}).T.round(3)
cv_table = pd.DataFrame(cv_scores).T.round(3)
best = max(models, key=lambda n: cv_scores[n]["f1"])

print(f"=== Held-out test set (n={len(test)}) ===")
display(test_table)
print(f"=== All {len(data)} labelled comments (ML = 5-fold CV) ===")
display(cv_table)
print("Best ML model (cross-validated macro F1):", best)

# TASK 4 DELIVERABLES
with open("outputs/ml_results.txt", "w", encoding="utf-8") as f:
    f.write("CS 413 FINAL PROJECT - ML-BASED SENTIMENT ANALYSIS RESULTS\n")
    f.write(f"Labelled comments: {len(data)} | train/test {len(train)}/{len(test)} | TF-IDF (1,2)-grams, min_df=2\n\n")
    f.write("\n".join(report))
    f.write(f"\nCOMPARISON ON THE SAME TEST SET (n={len(test)})\n{test_table.to_string()}\n")
    f.write(f"\nALL {len(data)} LABELLED COMMENTS (ML = 5-fold CV)\n{cv_table.to_string()}\n")
    f.write(f"\nBEST ML MODEL: {best}\n")

fig, ax = plt.subplots(figsize=(5, 4.2))
ConfusionMatrixDisplay(confusion_matrix(test["label"], test_preds[best], labels=LABELS),
                       display_labels=[l.capitalize() for l in LABELS]).plot(ax=ax, cmap="Blues", colorbar=False)
ax.set_title(f"{best} - test set (n={len(test)})", loc="left")
ax.set_xlabel("Predicted"); ax.set_ylabel("Actual (manual label)")
fig.tight_layout()
fig.savefig("outputs/confusion_matrix.png", dpi=160)
plt.show()
print("Saved outputs/ml_results.txt and outputs/confusion_matrix.png")
```

## Pseudocode (plain English)

```text
FOR EACH lexicon method m and its column col
    (VADER, TextBlob, AFINN, Lexicon majority vote):
    SET test_preds[m] = the test comments' values in col
    SET cv_scores[m]  = scores(y, data[col])   (on all 500)

SET test_table = scores(test labels, p) FOR EACH method in test_preds, rounded
SET cv_table   = cv_scores as a table, rounded
SET best = the model in models with the highest cv_scores F1

DISPLAY "=== Held-out test set (n=100) ===" and test_table
DISPLAY "=== All 500 labelled comments (ML = 5-fold CV) ===" and cv_table
DISPLAY "Best ML model (cross-validated macro F1):" + best


OPEN outputs/ml_results.txt for writing:
    WRITE the title
    WRITE the number of labelled comments, the train/test sizes and the TF-IDF settings
    WRITE every text in report
    WRITE test_table
    WRITE cv_table
    WRITE the name of best


CREATE a figure
DRAW the confusion matrix of best's test predictions vs the test labels
SET the title to "<best> - test set (n=100)"
SET the x-axis label to "Predicted" and the y-axis label to "Actual (manual label)"
SAVE the figure as outputs/confusion_matrix.png
SHOW the figure

DISPLAY "Saved outputs/ml_results.txt and outputs/confusion_matrix.png"
```

## What it does
Scores the 4 lexicon methods on the **same** test comments and the same 500 labels, builds the comparison tables, picks the best ML model, saves `ml_results.txt` and plots the best model's confusion matrix.

## Line by line
| Code | Meaning |
|---|---|
| `test_preds[m] = test[col].values` | A lexicon's labels for the 100 test comments; no training needed. |
| `cv_scores[m] = scores(y, data[col])` | Lexicon score on all 500. |
| `pd.DataFrame({...}).T.round(3)` | Comparison table: one row per method. |
| `best = max(models, key=lambda n: cv_scores[n]["f1"])` | Best ML model = highest **cross-validated macro F1** → Logistic Regression. |
| `open("outputs/ml_results.txt", "w")` | Writes all reports and tables (Task 4 deliverable). |
| `ConfusionMatrixDisplay(confusion_matrix(...))` | Rows = actual label, columns = predicted label. |

## Results on the test set (n = 100)
| Method | Accuracy | Macro F1 |
|---|---|---|
| Majority baseline | 0.730 | 0.281 |
| **Logistic Regression** | 0.660 | **0.460** |
| Naive Bayes | 0.760 | 0.440 |
| VADER | 0.480 | 0.395 |
| TextBlob | 0.460 | 0.412 |
| AFINN | 0.540 | 0.445 |

On all 500 (CV): LR **0.482**, AFINN 0.438, VADER 0.427, NB 0.365.

## Confusion matrix of Logistic Regression
| | pred neg | pred neu | pred pos |
|---|---|---|---|
| actual negative (73) | **55** | 11 | 7 |
| actual neutral (20) | 8 | **10** | 2 |
| actual positive (7) | 6 | 0 | **1** |

## Possible teacher questions
- **Naive Bayes has higher accuracy. Why isn't it the best?** It predicts "negative" almost every time and **never** predicts positive. Its accuracy is high only because 73% of comments are negative. Macro F1 exposes this.
- **How do you read a confusion matrix?** The diagonal = correct predictions. Row "actual negative", column "pred positive" = 7 negative comments wrongly called positive.
