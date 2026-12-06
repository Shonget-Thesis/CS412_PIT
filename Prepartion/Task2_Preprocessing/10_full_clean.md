# Step 12 – `full_clean()`

*Notebook: cell 29 · Task: Task 2 – Preprocessing*

## Code

```python
def full_clean(text):
    """For ML: lowercase, emojis -> words, no URLs / numbers / punctuation."""
    text = HANDLE.sub(" ", URL.sub(" ", text)).replace("@user", " ")
    text = emoji.demojize(text, delimiters=(" emoji_", " "))
    text = text.lower().replace("’", "'")
    text = re.sub(r"n't\b", " not", text)
    text = re.sub(r"[^a-z_\s]", " ", text)
    return " ".join(text.split())
```

## Pseudocode (plain English)

```text
FUNCTION full_clean(text)
    (used for the ML model)

    SET text = text with every URL, HANDLE and "@user" replaced by a space

    SET text = text with every emoji changed into a word
        (😂 becomes " emoji_face_with_tears_of_joy ")

    SET text = text in lowercase, with ’ changed to '

    SET text = text with every "n't" changed to " not"
        (don't becomes do not)

    SET text = text with every character that is NOT a-z, "_" or a space
               replaced by a space
        (numbers and punctuation disappear)

    RETURN text with multiple spaces squeezed into one

END FUNCTION
```

## What it does
**Full** cleaning for the **ML model**: lowercase, emojis → words, expand `n't`, remove numbers and punctuation.

**Example:** `"You're right, don't go back 😂"` → `"you re right do not go back emoji_face_with_tears_of_joy"`

## Line by line
| Code | Meaning |
|---|---|
| `HANDLE.sub(...URL.sub(...))` | Remove links and usernames (same as `light_clean`). |
| `emoji.demojize(text, delimiters=(" emoji_", " "))` | `😂` → ` emoji_face_with_tears_of_joy `. The emoji becomes a **word**, so the model can learn from it. |
| `text.lower().replace("’", "'")` | Lowercase; turn curly apostrophes into straight ones. |
| `re.sub(r"n't\b", " not", text)` | `don't` → `do not`, `isn't` → `is not`, so the negation survives as the word `not`. |
| `re.sub(r"[^a-z_\s]", " ", text)` | Keep only letters, `_` (for emoji words) and spaces; numbers and punctuation are removed. |
| `" ".join(text.split())` | Tidy spaces. |

## Possible teacher questions
- **Why turn emojis into words?** They carry emotion. In this dataset 😂 turned out to be the strongest **negative** feature (mockery).
