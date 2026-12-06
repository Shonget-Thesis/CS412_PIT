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

DISPLAY the original and the translation

COMPARE the length of each translation to its original

FIND translations less than half as long as the original

DISPLAY those translations for checking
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
