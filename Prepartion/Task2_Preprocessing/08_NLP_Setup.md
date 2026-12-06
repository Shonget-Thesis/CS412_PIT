# Step 11 – Set up the NLP libraries

*Notebook: cell 27 · Task: Task 2 – Preprocessing*

## Code

```python
!pip install -q vaderSentiment textblob afinn emoji nltk

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import nltk, emoji, re
from nltk.corpus import stopwords, wordnet
from nltk.stem import WordNetLemmatizer

for pkg in ["punkt", "punkt_tab", "stopwords", "wordnet", "omw-1.4",
            "averaged_perceptron_tagger", "averaged_perceptron_tagger_eng"]:
    nltk.download(pkg, quiet=True)

os.makedirs("outputs/charts", exist_ok=True)
pd.set_option("display.max_colwidth", 120)

if "final" not in globals():                      # Option B: collection was skipped
    if not os.path.exists("outputs/translated_comments.csv"):
        from google.colab import files
        print("Upload translated_comments.csv")
        up = files.upload()
        os.replace(next(iter(up)), "outputs/translated_comments.csv")
    final = pd.read_csv("outputs/translated_comments.csv")

final["text_en"] = final["text_en"].fillna("").astype(str)
print(f"{len(final):,} comments ready for preprocessing")
```

## Pseudocode (plain English)

```text
INSTALL vaderSentiment, textblob, afinn, emoji, nltk
IMPORT os, numpy, pandas, matplotlib, nltk, emoji, re, stopwords, wordnet, WordNetLemmatizer

FOR EACH pkg IN [punkt, stopwords, wordnet, omw-1.4, POS taggers]:
    DOWNLOAD pkg
CREATE folder "outputs/charts"

IF final not defined:                       // Steps 1-10 skipped
    IF translated_comments.csv missing:
        UPLOAD it
    final = LOAD translated_comments.csv

final.text_en = text_en, missing -> ""
PRINT len(final)
```

## What it does
Installs/imports the NLP libraries and downloads NLTK's data files. It also lets you **start here** by uploading `translated_comments.csv` (skipping Steps 1–10).

## Line by line
| Code | Meaning |
|---|---|
| `!pip install -q vaderSentiment textblob afinn emoji nltk` | The three lexicons + emoji + NLTK. |
| `nltk.download(pkg)` | `punkt` = tokenizer model, `stopwords` = stopword list, `wordnet`/`omw-1.4` = lemmatizer dictionary, `averaged_perceptron_tagger` = POS tagger. |
| `if "final" not in globals():` | If Task 1–2 weren't run in this session, load the CSV instead (upload it if needed). |
| `final["text_en"].fillna("").astype(str)` | Make sure every comment is a string. |
