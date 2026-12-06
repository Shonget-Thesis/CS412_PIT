# Step 8 – Load the NLLB-200 translation model

*Notebook: cell 19 · Task: Task 2 – Preprocessing*

## Code

```python
MODEL_NAME = "facebook/nllb-200-distilled-600M"
device = "cuda" if torch.cuda.is_available() else "cpu"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME).to(device).eval()
print(f"Model loaded on {device.upper()}")
```

## Pseudocode (plain English)

```text
SET the model name to Meta's NLLB-200 translation model

IF a GPU is available:
    USE the GPU

OTHERWISE:
    USE the CPU

DOWNLOAD and LOAD the tokenizer
    (it converts text into numbers the model understands, and back)

DOWNLOAD and LOAD the translation model
MOVE the model to the GPU or CPU
SET the model to "use only" mode (no training)

DISPLAY where the model is running (GPU or CPU)
```

## What it does
Downloads and loads Meta's **NLLB-200** ("No Language Left Behind") model, which translates between 200 languages including Tagalog and Cebuano.

## Line by line
| Code | Meaning |
|---|---|
| `"facebook/nllb-200-distilled-600M"` | The model name on Hugging Face. *Distilled* = smaller, faster version; 600M parameters. |
| `device = "cuda" if ... else "cpu"` | Use the GPU if there is one. |
| `AutoTokenizer.from_pretrained` | The tokenizer turns text into the number IDs the model reads. |
| `AutoModelForSeq2SeqLM` | A *sequence-to-sequence* model: text in → text out (encoder–decoder). |
| `.to(device).eval()` | Move to GPU/CPU; `eval()` = inference mode (no training behaviour such as dropout). |

## Possible teacher questions
- **Why not Google Translate?** It needs a paid API or scraping (against the rules). NLLB is free, runs offline, and gives reproducible results.
