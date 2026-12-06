# Step 9 – Save `translated_comments.csv`

*Notebook: cell 23 · Task: Task 2 – Preprocessing*

## Code

```python
df["text_en"] = df["text"].map(translations).fillna(df["text"])
df["translated"] = needs_translation
final = df.drop(columns="nllb_code")

final.to_csv("outputs/translated_comments.csv", index=False, encoding="utf-8-sig")

print(f"Saved {len(final):,} comments -> outputs/translated_comments.csv\n")
summary = final["language"].value_counts().rename("comments").to_frame()
summary["share"] = (summary["comments"] / len(final) * 100).round(1).astype(str) + "%"
display(summary)
print(f"Translated: {final['translated'].sum()}   Kept as is: {(~final['translated']).sum()}")
```

## Pseudocode (plain English)

```text
ADD the English text to each comment
    (use the original text if it was not translated)

MARK which comments were translated

REMOVE the translation code column

SAVE the table as translated_comments.csv

DISPLAY how many comments are in each language

DISPLAY how many were translated
```

## What it does
Adds the English text to the table and saves the **translation deliverable**.

## Line by line
| Code | Meaning |
|---|---|
| `df["text"].map(translations)` | Look up each comment's translation. |
| `.fillna(df["text"])` | English comments have no translation, so use the original text. |
| `df["translated"] = needs_translation` | True/False flag column. |
| `df.drop(columns="nllb_code")` | That code was only needed for the model. |
| `value_counts()` + `share` | Table of languages and their percentage. |

## New columns
`language`, `text_en` (English version; the one used from now on) and `translated`.
