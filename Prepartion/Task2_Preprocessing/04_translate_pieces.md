# Step 8 – `translate_pieces()`

*Notebook: cell 20 · Task: Task 2 – Preprocessing*

## Code

```python
PIECES_PER_RUN = 32 if device == "cuda" else 4  # how many pieces the model translates together

def translate_pieces(pieces, src_code):
    """Translate a list of sentences from src_code to English."""
    tokenizer.src_lang = src_code
    results = []
    for i in range(0, len(pieces), PIECES_PER_RUN):
        group = pieces[i:i + PIECES_PER_RUN]
        inputs = tokenizer(group, return_tensors="pt", padding=True, truncation=True, max_length=200).to(device)
        with torch.inference_mode():
            out = model.generate(
                **inputs,
                forced_bos_token_id=tokenizer.convert_tokens_to_ids("eng_Latn"),  # target = English
                max_new_tokens=200,
                num_beams=2,
            )
        results += tokenizer.batch_decode(out, skip_special_tokens=True)
    return results
```

## Pseudocode (plain English)

```text
IF device is "cuda":
    SET PIECES_PER_RUN = 32
OTHERWISE:
    SET PIECES_PER_RUN = 4


FUNCTION translate_pieces(pieces, src_code)

    SET tokenizer's source language = src_code
    SET results = empty list

    FOR i = 0, then every PIECES_PER_RUN, up to the number of pieces:
        SET group = pieces from i to i + PIECES_PER_RUN

        SET inputs = tokenizer(group):
            - convert the text into numbers (tokens)
            - pad all pieces to the same length
            - cut pieces longer than 200 tokens
            - move them to device

        WITHOUT tracking gradients (no training):
            SET out = model.generate(inputs) with:
                - output language forced to English ("eng_Latn")
                - at most 200 new tokens
                - beam search with 2 beams

        ADD tokenizer.batch_decode(out) to results
            (numbers back into English text, without special tokens)

    RETURN results

END FUNCTION


DISPLAY split_pieces of an example comment
```

## What it does
Translates a list of sentences **from one source language to English**, in batches.

**Input:** `pieces` (list of sentences), `src_code` (e.g. `"tgl_Latn"`)
**Output:** list of English sentences (same order)

## Line by line
| Code | Meaning |
|---|---|
| `tokenizer.src_lang = src_code` | Tells the tokenizer the source language (NLLB needs it). |
| `for i in range(0, len(pieces), PIECES_PER_RUN)` | Process 32 pieces at a time on GPU (4 on CPU). This is **batching**: faster than one by one. |
| `tokenizer(group, return_tensors="pt", padding=True, truncation=True, max_length=200)` | Text → PyTorch tensors; `padding` makes all pieces the same length; `truncation` cuts anything over 200 tokens. |
| `with torch.inference_mode():` | No gradients are needed, which saves memory and time. |
| `model.generate(...)` | Produces the translation. |
| `forced_bos_token_id=...("eng_Latn")` | Forces the **target language = English**. |
| `max_new_tokens=200` | Maximum output length. |
| `num_beams=2` | **Beam search**: keeps the 2 best candidate translations at each step, which gives better quality than greedy decoding. |
| `tokenizer.batch_decode(out, skip_special_tokens=True)` | Token IDs → text, without special tokens. |
