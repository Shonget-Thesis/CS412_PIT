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
INSTALL the NLP libraries:
    - vaderSentiment, textblob, afinn (the three lexicons)
    - emoji (to turn emojis into words)
    - nltk (for tokenizing, stopwords, and lemmatizing)

LOAD the libraries

DOWNLOAD the NLTK data files:
    - the tokenizer
    - the stopword list
    - the WordNet dictionary (for lemmatizing)
    - the part-of-speech tagger

CREATE the folder outputs/charts

IF the translated comments are not loaded yet
   (Tasks 1 and 2 were skipped):

    IF the file translated_comments.csv does not exist:
        ASK the user to upload it

    LOAD translated_comments.csv

MAKE SURE every English text is a string
    (replace missing text with an empty string)

DISPLAY how many comments are ready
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
