# Task 3 – Lexicon-Based Sentiment
**Goal:** score every comment with three sentiment **lexicons** (dictionaries of words with sentiment scores) and turn each score into a label: negative, neutral or positive.

| Lexicon | Score | Label rule |
|---|---|---|
| VADER | `compound` −1 to +1 | ≥ 0.05 positive · ≤ −0.05 negative · else neutral |
| TextBlob | `polarity` −1 to +1 | > 0 positive · < 0 negative · 0 neutral |
| AFINN | sum of word scores (−5 to +5 each) | > 0 positive · < 0 negative · 0 neutral |

**Output:** `outputs/lexicon_results.csv` + charts. Script version: `task3_lexicons()` in `sentiment_analysis.py`.

## Files in this folder

| File | Notebook | Content |
|---|---|---|
| [01_to_label.md](01_to_label.md) | cell 34 | Step 13 – `to_label()` |
| [02_Lexicon_Scoring.md](02_Lexicon_Scoring.md) | cell 34 | Step 13 – Scoring with VADER, TextBlob and AFINN |
| [03_majority.md](03_majority.md) | cell 34 | Step 13 – `majority()` |
| [04_Summary_Charts.md](04_Summary_Charts.md) | cell 37 | Step 14 – Summary charts and agreement |
