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
SET MAX_PIECE_CHARS = 200


FUNCTION split_pieces(text)

    SET letters = every letter in text

    IF letters is not empty
       AND more than 70% of letters are capitals:
        SET text = text in lowercase
        (ALL-CAPS translates badly)

    SET sentences = text SPLIT after . ! ? … or at new lines, each trimmed
    SET sentences = only the sentences that contain a letter,
                    with extra spaces squeezed

    SET pieces = empty list

    FOR EACH sentence s in sentences:

        WHILE s is longer than MAX_PIECE_CHARS:
            SET cut = position of the last comma or space before character 200
            IF cut is 50 or less:
                SET cut = MAX_PIECE_CHARS
            ADD s up to cut to pieces
            SET s = the rest of s after cut

        IF pieces is not empty AND the last piece is shorter than 20 characters:
            JOIN s onto the last piece
            (short bits translate better with context)
        OTHERWISE IF s is not empty:
            ADD s to pieces

    IF pieces is empty:
        RETURN [ text with extra spaces squeezed ]

    RETURN pieces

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
