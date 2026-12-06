# Step 1 – Install and import libraries

*Notebook: cells 2–3 · Task: Task 1 – Data Collection*

## Code

```python
!pip install -q google-api-python-client lingua-language-detector sentencepiece

import json
import re
import time

import pandas as pd
import torch
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from lingua import Language, LanguageDetectorBuilder
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

import os
os.makedirs("outputs", exist_ok=True)
pd.set_option("display.max_colwidth", 120)
print("Libraries loaded. GPU available:", torch.cuda.is_available())
```

## Pseudocode (plain English)

```text
RUN pip to install:
    - google-api-python-client
    - lingua-language-detector
    - sentencepiece

IMPORT json, re, time
IMPORT pandas as pd
IMPORT torch
IMPORT build and HttpError from the YouTube API client
IMPORT Language and LanguageDetectorBuilder from lingua
IMPORT AutoModelForSeq2SeqLM and AutoTokenizer from transformers
IMPORT os

CREATE the folder "outputs" (no error if it already exists)
SET pandas to show up to 120 characters per column

DISPLAY "Libraries loaded. GPU available:" + True or False
```

## What it does
Installs the libraries that Colab doesn't have, imports everything Task 1 and Task 2 need, and creates the `outputs/` folder.

## Line by line
| Code | Meaning |
|---|---|
| `!pip install -q ...` | `!` runs a shell command in Colab; `-q` = quiet. Installs the YouTube API client, the `lingua` language detector and `sentencepiece` (needed by the NLLB tokenizer). |
| `from googleapiclient.discovery import build` | `build()` creates the YouTube API client object. |
| `HttpError` | Error class raised when the API refuses a request (e.g. comments disabled). |
| `lingua` | Offline language detector used in Step 7. |
| `AutoModelForSeq2SeqLM, AutoTokenizer` | Hugging Face classes that load the NLLB translation model (Step 8). |
| `os.makedirs("outputs", exist_ok=True)` | Makes the output folder; `exist_ok` = no error if it's already there. |
| `torch.cuda.is_available()` | Checks for a GPU. Translation is much faster on GPU. |

## Possible teacher questions
- **Why `-q`?** Only to hide the long install log.
- **Why not install pandas/torch?** Colab already has them preinstalled.
