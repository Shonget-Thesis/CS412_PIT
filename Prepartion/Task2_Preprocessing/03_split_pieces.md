# Step 8 – `split_pieces()`

*Notebook: cell 20 · Task: Task 2 – Preprocessing*

## Code

```python
MAX_PIECE_CHARS = 200                          # longest piece sent to the model at once

def split_pieces(text):
    """Split a comment into sentences for more faithful translation."""
    letters = [c for c in text if c.isalpha()]
    if letters and sum(c.isupper() for c in letters) / len(letters) > 0.7:
        text = text.lower()                                       # ALL-CAPS -> lowercase

    sentences = [s.strip() for s in re.split(r"(?<=[.!?…])\s+|\n+", text)]
    sentences = [" ".join(s.split()) for s in sentences if re.search(r"[^\W\d_]", s)]  # drop emoji-only bits

    pieces = []
    for s in sentences:
        while len(s) > MAX_PIECE_CHARS:                           # very long run-on sentence
            cut = max(s.rfind(",", 0, MAX_PIECE_CHARS), s.rfind(" ", 0, MAX_PIECE_CHARS))
            cut = cut if cut > 50 else MAX_PIECE_CHARS
            pieces.append(s[:cut + 1].strip())
            s = s[cut + 1:].strip()
        if pieces and len(pieces[-1]) < 20:                       # glue tiny bits ("Ayan na!") to the next
            pieces[-1] = f"{pieces[-1]} {s}"
        elif s:
            pieces.append(s)
    return pieces or [" ".join(text.split())]
```

## Pseudocode (plain English)

```text
SET the longest allowed piece to 200 characters


FUNCTION split_pieces(text)

    GET all the letters in the text

    IF more than 70% of the letters are capital letters:
        CHANGE the text to lowercase
        (shouting in ALL CAPS translates badly)

    SPLIT the text into sentences at . ! ? … or new lines

    REMOVE sentences that have no letters (emoji-only parts)

    CREATE an empty list of pieces

    FOR EACH sentence:

        WHILE the sentence is longer than 200 characters:
            FIND the last comma or space before character 200
            CUT the sentence there
            ADD the first part to the list of pieces
            CONTINUE with the remaining part

        IF the previous piece is very short (under 20 characters):
            JOIN this sentence to the previous piece
            (short parts translate better with context)

        OTHERWISE:
            ADD the sentence to the list as a new piece

    IF the list is empty:
        RETURN the whole text as one piece

    RETURN the list of pieces

END FUNCTION
```

## What it does
Splits a comment into **sentence-sized pieces** before translation. NLLB skips or repeats text when the input is long, so short pieces translate more faithfully.

**Input:** `"What happen bella? The administration failed... Naka focus sa impeachment. Mga hung hang!"`
**Output:** a list of sentences

## Line by line
| Code | Meaning |
|---|---|
| `letters = [c for c in text if c.isalpha()]` | All letters in the comment. |
| `sum(c.isupper() ...) / len(letters) > 0.7` → `text.lower()` | If more than 70% of the letters are capitals (shouting), lowercase it; the model translates ALL-CAPS badly. |
| `re.split(r"(?<=[.!?…])\s+|\n+", text)` | Split after `.`, `!`, `?`, `…` or at new lines. `(?<=...)` keeps the punctuation on the sentence. |
| `if re.search(r"[^\W\d_]", s)` | Drop pieces with no letters (emoji-only bits). |
| `while len(s) > MAX_PIECE_CHARS:` | A run-on sentence longer than 200 characters is cut at the last comma or space before 200. |
| `cut if cut > 50 else MAX_PIECE_CHARS` | Avoid tiny cuts; if no good break point, cut at 200. |
| `if pieces and len(pieces[-1]) < 20:` | Very short pieces ("Ayan na!") are **glued** to the next one, since they translate better with context. |
| `return pieces or [...]` | If nothing is left, return the whole text as one piece. |
