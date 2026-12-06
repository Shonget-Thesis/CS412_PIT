# Step 8 – Translate all non-English comments

*Notebook: cell 21 · Task: Task 2 – Preprocessing*

## Code

```python
needs_translation = ~df["language"].isin(["en", "none"])
todo = df.loc[needs_translation, ["text", "nllb_code"]].drop_duplicates("text")
print(f"Translating {len(todo)} comments...")

translations = {}
start = time.time()
for src_code, group in todo.groupby("nllb_code"):
    texts = group["text"].tolist()
    pieces, owners = [], []
    for t in texts:
        for p in split_pieces(t):
            pieces.append(p)
            owners.append(t)
    english = translate_pieces(pieces, src_code)
    for t in texts:
        translations[t] = " ".join(e for o, e in zip(owners, english) if o == t)
    print(f"  {src_code}: {len(texts)} comments done  ({time.time() - start:.0f}s)")

print(f"Finished in {(time.time() - start) / 60:.1f} minutes")
```

## Pseudocode (plain English)

```text
FIND the comments that need translation
    (every comment that is NOT English and NOT emoji-only)

KEEP each unique comment text only once

DISPLAY how many comments will be translated

CREATE an empty dictionary for the translations

FOR EACH source language:

    FOR EACH comment in that language:
        SPLIT the comment into pieces using split_pieces
        REMEMBER which comment each piece belongs to

    TRANSLATE all the pieces using translate_pieces

    FOR EACH comment in that language:
        JOIN its English pieces back together
        SAVE the result in the dictionary

    DISPLAY the progress and the time taken

END FOR

DISPLAY the total time in minutes
```

## What it does
Uses `split_pieces()` and `translate_pieces()` on every non-English comment, then glues each comment's pieces back together.

## Line by line
| Code | Meaning |
|---|---|
| `needs_translation = ~df["language"].isin(["en", "none"])` | Everything except English and emoji-only. |
| `.drop_duplicates("text")` | Identical comments are translated only once. |
| `todo.groupby("nllb_code")` | Group by source language, because `translate_pieces` needs one language per call. |
| `pieces.append(p); owners.append(t)` | Remember which comment each piece came from. |
| `" ".join(e for o, e in zip(owners, english) if o == t)` | Re-join the English pieces of each comment. |
| `translations[t] = ...` | Dict: original text → English text. |

## Result
206 comments translated.
