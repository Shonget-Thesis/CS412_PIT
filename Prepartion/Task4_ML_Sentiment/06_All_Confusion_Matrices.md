# Step 17 – Confusion matrices for every method

*Notebook: cell 45 · Task: Task 4 – ML-Based Sentiment Analysis*

## Code

```python
# Confusion matrices for every method, side by side
names = [n for n in test_preds if n != "Majority baseline"]
fig, axes = plt.subplots(2, 3, figsize=(13, 8))
for ax, n in zip(axes.flat, names):
    ConfusionMatrixDisplay(confusion_matrix(test["label"], test_preds[n], labels=LABELS),
                           display_labels=[l.capitalize() for l in LABELS]).plot(ax=ax, cmap="Blues", colorbar=False)
    ax.set_title(f"{n} (macro F1 {f1_score(test['label'], test_preds[n], average='macro'):.2f})", loc="left", fontsize=10)
fig.tight_layout()
fig.savefig("outputs/charts/confusion_matrices_all_methods.png", dpi=160)
plt.show()
```

## Pseudocode (plain English)

```text
SET names = every method in test_preds EXCEPT "Majority baseline"   (6 methods)

CREATE a figure with 2 rows x 3 charts

FOR EACH chart ax and method n in names:
    DRAW the confusion matrix of n's test predictions vs the test labels
    SET the title to "<n> (macro F1 <score>)"

SAVE the figure as outputs/charts/confusion_matrices_all_methods.png
SHOW the figure
```

## What it does
Draws a 2 × 3 grid with the confusion matrix of all 6 methods (LR, NB, VADER, TextBlob, AFINN, majority vote) on the same test set → `charts/confusion_matrices_all_methods.png`.

| Code | Meaning |
|---|---|
| `names = [n for n in test_preds if n != "Majority baseline"]` | Every method except the baseline. |
| `plt.subplots(2, 3)` / `axes.flat` | 6 charts, looped in order. |
| `f1_score(..., average='macro')` | Macro F1 shown in each title. |

Good for showing **where** each method goes wrong, e.g. VADER calling many negative comments positive.
