# Step 13 – `to_label()`

*Notebook: cell 34 · Task: Task 3 – Lexicon-Based Sentiment*

## Code

```python
LABELS = ["negative", "neutral", "positive"]


def to_label(score, threshold=0.0):
    return "positive" if score > threshold else "negative" if score < -threshold else "neutral"
```

## Pseudocode (plain English)

```text
SET LABELS = ["negative", "neutral", "positive"]


FUNCTION to_label(score, threshold = 0.0)

    IF score > threshold:
        RETURN "positive"

    IF score < -threshold:
        RETURN "negative"

    OTHERWISE:
        RETURN "neutral"

END FUNCTION


NOTE: VADER calls to_label(score, 0.05).
      TextBlob and AFINN use the default threshold 0.
```

## What it does
Turns a **number** (a sentiment score) into a **label**.

**Input:** `score`, `threshold` (default 0)
**Output:** `"positive"`, `"negative"` or `"neutral"`

| Call | Result |
|---|---|
| `to_label(0.36, 0.05)` | positive (0.36 > 0.05) |
| `to_label(0.02, 0.05)` | neutral (between −0.05 and 0.05) |
| `to_label(-3)` | negative |
| `to_label(0)` | neutral |

## How it works
A one-line **conditional expression**: `A if cond1 else B if cond2 else C`
- score above `+threshold` → positive
- score below `-threshold` → negative
- otherwise → neutral

## Possible teacher questions
- **Why threshold 0.05 for VADER only?** It is the standard cut-off recommended by VADER's authors (Hutto & Gilbert, 2014). TextBlob and AFINN use 0, so any positive or negative score counts.
