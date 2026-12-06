# Step 12 – `light_clean()`

*Notebook: cell 29 · Task: Task 2 – Preprocessing*

## Code

```python
URL = re.compile(r"https?://\S+|www\.\S+")
HANDLE = re.compile(r"(?<![\w@])@[A-Za-z][\w.\-]{2,}")


def light_clean(text):
    """For the lexicons: keep case, punctuation and emojis (VADER uses them)."""
    text = HANDLE.sub(" ", URL.sub(" ", text)).replace("@user", " ")
    return " ".join(text.split())
```

## Pseudocode (plain English)

```text
SET URL    = a pattern that finds web links (http..., www...)
SET HANDLE = a pattern that finds @usernames


FUNCTION light_clean(text)
    (used for the lexicons)

    SET text = text with every URL replaced by a space
    SET text = text with every HANDLE replaced by a space
    SET text = text with "@user" replaced by a space

    RETURN text with multiple spaces squeezed into one

    NOTE: capitals, punctuation (!!!) and emojis are kept,
          because VADER uses them to measure intensity

END FUNCTION
```

## What it does
**Light** cleaning for the **lexicons** (VADER, TextBlob, AFINN): removes only links and usernames, and keeps everything else.

**Example:** `"@user LOOK at this!!! 😡 https://t.co/x"` → `"LOOK at this!!! 😡"`

## Line by line
| Code | Meaning |
|---|---|
| `URL.sub(" ", text)` | Replace links with a space. |
| `HANDLE.sub(" ", ...)` | Remove `@usernames`. |
| `.replace("@user", " ")` | Remove the `@user` mask added in Task 1. |
| `" ".join(text.split())` | Collapse multiple spaces into one. |

## Why so little cleaning?
VADER **uses** capital letters, `!!!` and emojis to measure intensity: "GOOD!!!" scores higher than "good". Lowercasing or removing punctuation would destroy that information.
