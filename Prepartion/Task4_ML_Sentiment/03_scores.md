# Step 16 – `scores()`

*Notebook: cell 42 · Task: Task 4 – ML-Based Sentiment Analysis*

## Code

```python
def scores(y_true, y_pred):
    p, r, f, _ = precision_recall_fscore_support(y_true, y_pred, labels=LABELS, average="macro", zero_division=0)
    return {"accuracy": accuracy_score(y_true, y_pred), "precision": p, "recall": r, "f1": f}
```

## Pseudocode (plain English)

```text
FUNCTION scores(y_true, y_pred)

    FOR EACH label (negative, neutral, positive):
        CALCULATE precision:
            of the comments predicted as this label, how many were correct?

        CALCULATE recall:
            of the comments that really have this label, how many were found?

        CALCULATE F1:
            the balance between precision and recall

    CALCULATE the macro average:
        the simple average of the 3 labels
        (each label counts equally, no matter how many comments it has)

    CALCULATE accuracy:
        the % of all predictions that were correct

    RETURN accuracy, precision, recall, and F1

END FUNCTION
```

## What it does
Computes the 4 evaluation metrics for any method.

**Input:** `y_true` (the manual labels), `y_pred` (a method's predictions)
**Output:** `{"accuracy", "precision", "recall", "f1"}`

## Line by line
| Code | Meaning |
|---|---|
| `precision_recall_fscore_support(..., average="macro")` | Precision, recall and F1 per class, then the **simple average** of the 3 classes. |
| `labels=LABELS` | Always use all 3 classes, even if a method never predicts one. |
| `zero_division=0` | If a class is never predicted, its precision is 0 instead of an error. |
| `_` | The 4th value (support = count per class) isn't needed. |
| `accuracy_score` | % of predictions that are correct. |

## The metrics
| Metric | Question it answers |
|---|---|
| **Accuracy** | Out of all comments, how many were right? |
| **Precision** | When it says "positive", how often is it right? (TP / (TP + FP)) |
| **Recall** | Of all real positives, how many did it find? (TP / (TP + FN)) |
| **F1** | Harmonic mean of precision and recall: 2·P·R / (P + R) |

## Possible teacher questions
- **Why macro and not weighted / accuracy?** With 73% negative comments, always saying "negative" already gets 0.73 accuracy. Macro averaging counts each class **equally**, so a model that ignores the positive class is punished. That's why macro F1 is our main metric.
