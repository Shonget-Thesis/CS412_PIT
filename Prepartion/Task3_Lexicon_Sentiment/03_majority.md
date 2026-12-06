# Step 13 – `majority()`

*Notebook: cell 34 · Task: Task 3 – Lexicon-Based Sentiment*

## Code

```python
def majority(row):
    votes = pd.Series([row.vader_label, row.textblob_label, row.afinn_label]).value_counts()
    return votes.index[0] if votes.iloc[0] >= 2 else "neutral"
```

## Pseudocode (plain English)

```text
FUNCTION majority(row)

    SET votes = COUNT how many times each label appears in
                [row.vader_label, row.textblob_label, row.afinn_label],
                most common first

    IF the most common label has 2 or more votes:
        RETURN that label

    OTHERWISE (all three labels are different):
        RETURN "neutral"

END FUNCTION
```

## What it does
Combines the three lexicons into **one label by majority vote**.

**Input:** one row of the table (with `vader_label`, `textblob_label`, `afinn_label`)
**Output:** the label at least 2 lexicons agree on; `"neutral"` if all three disagree

| VADER | TextBlob | AFINN | Result |
|---|---|---|---|
| negative | neutral | negative | negative (2 votes) |
| positive | neutral | negative | neutral (all different) |

## Line by line
| Code | Meaning |
|---|---|
| `pd.Series([...]).value_counts()` | Counts the votes, most frequent first. |
| `votes.index[0]` | The label with the most votes. |
| `votes.iloc[0] >= 2` | Only accept it if at least 2 lexicons agree. |

## Possible teacher questions
- **Did the vote beat the single lexicons?** No. AFINN alone was slightly better (macro F1 0.44 vs 0.42), because the vote is dragged down by TextBlob's many neutrals.
