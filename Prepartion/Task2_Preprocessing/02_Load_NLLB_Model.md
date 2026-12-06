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
SET MODEL_NAME = "facebook/nllb-200-distilled-600M"

IF a GPU is available:
    SET device = "cuda"
OTHERWISE:
    SET device = "cpu"

SET tokenizer = DOWNLOAD and load the tokenizer of MODEL_NAME

SET model = DOWNLOAD and load the model of MODEL_NAME
            MOVE it to device
            SWITCH it to evaluation mode (use only, no training)

DISPLAY "Model loaded on CUDA" or "Model loaded on CPU"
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
