# Step 6 – Remove empty and spam comments

*Notebook: cell 14 · Task: Task 1 – Data Collection*

## Code

```python
MAX_COMMENT_CHARS = 3000

df = raw.copy()
df["text"] = df["text"].fillna("").astype(str).str.strip()

empty = df["text"] == ""
spam = df["text"].str.len() > MAX_COMMENT_CHARS
print(f"Empty comments removed: {empty.sum()}")
print(f"Spam comments removed (over {MAX_COMMENT_CHARS} characters): {spam.sum()}")
if spam.any():
    display(df.loc[spam, ["comment_no", "video_id"]].assign(length=df.loc[spam, "text"].str.len()))

df = df[~empty & ~spam].reset_index(drop=True)
print(f"\nComments after cleaning: {len(df):,}")
```

## Pseudocode (plain English)

```text
SET MAX_COMMENT_CHARS = 3000

SET df = a copy of raw

FOR EACH comment's "text":
    REPLACE missing text with ""
    CONVERT it to a string
    REMOVE spaces at the start and end

SET empty = True for each comment whose text is ""
SET spam  = True for each comment longer than MAX_COMMENT_CHARS

DISPLAY "Empty comments removed:" + how many are empty
DISPLAY "Spam comments removed (over 3000 characters):" + how many are spam

IF any comment is spam:
    DISPLAY a table of the spam comments: comment_no, video_id, length

SET df = only the rows that are NOT empty AND NOT spam
RENUMBER the rows from 0

DISPLAY "Comments after cleaning:" + the number of rows in df
```

## What it does
Removes rows with **no text** and **spam** (comments over 3,000 characters).

## Line by line
| Code | Meaning |
|---|---|
| `MAX_COMMENT_CHARS = 3000` | The spam cut-off. |
| `df = raw.copy()` | Work on a copy, so the raw data stays untouched. |
| `.fillna("").astype(str).str.strip()` | Missing text → empty string; remove spaces at the ends. |
| `empty = df["text"] == ""` | A True/False **mask** for empty rows. |
| `spam = df["text"].str.len() > MAX_COMMENT_CHARS` | Mask for very long rows. |
| `df[~empty & ~spam]` | `~` = NOT, `&` = AND → keep rows that are neither empty nor spam. |

## Result
4 spam comments removed (one account pasting the same ~7,000-character essay) → **2,988** comments left.

## Possible teacher questions
- **Why 3,000?** Normal comments in the data are far shorter; the only ones above it were the copy-pasted essays. They would distort word counts and TF-IDF.
