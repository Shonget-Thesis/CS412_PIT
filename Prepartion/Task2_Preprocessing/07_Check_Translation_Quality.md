# Step 10 – Check translation quality

*Notebook: cell 25 · Task: Task 2 – Preprocessing*

## Code

```python
sample = final[final["translated"]].sample(10, random_state=3)[["language", "text", "text_en"]]
display(sample)

ratio = final["text_en"].str.len() / final["text"].str.len()
suspect = final[final["translated"] & (ratio < 0.5)]
print(f"{len(suspect)} translations are less than half the original length - worth checking:")
display(suspect[["text", "text_en"]])
```

## Pseudocode (plain English)

```text
PICK 10 random translated comments

DISPLAY each one's language, original text, and English translation

FOR EACH translated comment:
    COMPARE the length of the English text with the original text

FIND the translations that are less than half as long as the original
    (the model may have left out part of the comment)

DISPLAY how many suspicious translations there are

DISPLAY them so they can be checked by hand
```

## What it does
A **manual quality check**: shows 10 random translations and flags suspicious ones.

| Code | Meaning |
|---|---|
| `.sample(10, random_state=3)` | 10 random translated comments (`random_state` → same sample every run). |
| `ratio = len(text_en) / len(text)` | Length of the translation compared to the original. |
| `ratio < 0.5` | A translation less than half as long probably **dropped content**. These are shown for checking. |

## Possible teacher questions
- **Limitations of the translation?** Slang and Taglish are sometimes mistranslated (e.g. "humihithit pa nang shabu" = "still smoking meth" became "still coughing…"), and sarcasm can be lost.
