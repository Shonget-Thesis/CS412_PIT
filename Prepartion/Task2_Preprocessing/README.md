# Task 2 – Preprocessing
**Goal:** get the text ready for analysis.

* **Part A – Translation (Steps 7–10):** the lexicons only understand English, so Tagalog/Taglish/Cebuano/other comments are translated to English with Meta's NLLB-200 model (offline).
* **Part B – NLP preprocessing (Steps 11–12):** cleaning, tokenization, stopword removal, lemmatization.

**Outputs:** `outputs/translated_comments.csv` (Part A) and `outputs/cleaned_comments.csv` (Part B).

Script versions: `task2_translate_comments.py` (Part A) and `task2_preprocess()` in `sentiment_analysis.py` (Part B).

## Files in this folder

| File | Notebook | Content |
|---|---|---|
| [01_detect.md](01_detect.md) | cell 16 | Step 7 – `detect()` (language detection) |
| [02_Load_NLLB_Model.md](02_Load_NLLB_Model.md) | cell 19 | Step 8 – Load the NLLB-200 translation model |
| [03_split_pieces.md](03_split_pieces.md) | cell 20 | Step 8 – `split_pieces()` |
| [04_translate_pieces.md](04_translate_pieces.md) | cell 20 | Step 8 – `translate_pieces()` |
| [05_Translation_Loop.md](05_Translation_Loop.md) | cell 21 | Step 8 – Translate all non-English comments |
| [06_Save_Translated.md](06_Save_Translated.md) | cell 23 | Step 9 – Save `translated_comments.csv` |
| [07_Check_Translation_Quality.md](07_Check_Translation_Quality.md) | cell 25 | Step 10 – Check translation quality |
| [08_NLP_Setup.md](08_NLP_Setup.md) | cell 27 | Step 11 – Set up the NLP libraries |
| [09_light_clean.md](09_light_clean.md) | cell 29 | Step 12 – `light_clean()` |
| [10_full_clean.md](10_full_clean.md) | cell 29 | Step 12 – `full_clean()` |
| [11_lemmatize.md](11_lemmatize.md) | cell 29 | Step 12 – `lemmatize()` |
| [12_Preprocessing_Pipeline.md](12_Preprocessing_Pipeline.md) | cells 29–31 | Step 12 – The full preprocessing pipeline |
