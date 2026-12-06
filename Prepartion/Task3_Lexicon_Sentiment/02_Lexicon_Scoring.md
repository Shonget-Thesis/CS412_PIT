# Step 13 – Scoring with VADER, TextBlob and AFINN

*Notebook: cell 34 · Task: Task 3 – Lexicon-Based Sentiment*

## Code

```python
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from textblob import TextBlob
from afinn import Afinn

LABELS = ["negative", "neutral", "positive"]
COLORS = {"negative": "#d0453a", "neutral": "#b5b4ad", "positive": "#2a78d6"}

# def to_label(...)  ->  explained in its own file

vader, afinn = SentimentIntensityAnalyzer(), Afinn(emoticons=True)
lex = clean[["comment_no", "video_id", "text_en", "lexicon_text"]].copy()

v = lex["lexicon_text"].map(vader.polarity_scores).apply(pd.Series)
lex[["vader_neg", "vader_neu", "vader_pos", "vader_compound"]] = v[["neg", "neu", "pos", "compound"]]
lex["vader_label"] = lex["vader_compound"].map(lambda s: to_label(s, 0.05))

blobs = lex["lexicon_text"].map(TextBlob)
lex["textblob_polarity"] = blobs.map(lambda b: b.sentiment.polarity)
lex["textblob_subjectivity"] = blobs.map(lambda b: b.sentiment.subjectivity)
lex["textblob_label"] = lex["textblob_polarity"].map(to_label)

lex["afinn_score"] = lex["lexicon_text"].map(afinn.score)
lex["afinn_label"] = lex["afinn_score"].map(to_label)

# def majority(...)  ->  explained in its own file

lex["lexicon_majority"] = lex.apply(majority, axis=1)

# TASK 3 DELIVERABLE
lex.drop(columns="lexicon_text").to_csv("outputs/lexicon_results.csv", index=False, encoding="utf-8-sig")
print("Saved outputs/lexicon_results.csv\n")

dist = pd.DataFrame({m: lex[col].value_counts(normalize=True) * 100
                     for m, col in [("VADER", "vader_label"), ("TextBlob", "textblob_label"),
                                    ("AFINN", "afinn_label"), ("Majority vote", "lexicon_majority")]}
                    ).reindex(LABELS).round(1)
print("Label distribution (% of comments):")
dist

# --- cell 35 ---
# Sample outputs for the slide
lex[["text_en", "vader_compound", "vader_label", "textblob_polarity", "textblob_label",
     "afinn_score", "afinn_label"]].sample(8, random_state=7)
```

## Pseudocode (plain English)

```text
IMPORT VADER, TextBlob and AFINN

SET LABELS = ["negative", "neutral", "positive"]
SET COLORS = red for negative, gray for neutral, blue for positive

(to_label is defined here)

SET vader = a new VADER analyzer
SET afinn = a new AFINN scorer (that also scores emoticons like :) )

SET lex = a copy of clean with the columns comment_no, video_id, text_en, lexicon_text


-- VADER --
SET v = vader.polarity_scores(lexicon_text) FOR EACH comment
SET lex vader_neg, vader_neu, vader_pos, vader_compound = v's neg, neu, pos, compound
SET lex["vader_label"] = to_label(vader_compound, 0.05) FOR EACH comment

-- TextBlob --
SET blobs = TextBlob(lexicon_text) FOR EACH comment
SET lex["textblob_polarity"]     = each blob's polarity      (-1 to +1)
SET lex["textblob_subjectivity"] = each blob's subjectivity  (0 to 1)
SET lex["textblob_label"]        = to_label(textblob_polarity)

-- AFINN --
SET lex["afinn_score"] = afinn.score(lexicon_text) FOR EACH comment
SET lex["afinn_label"] = to_label(afinn_score)


(majority is defined here)

SET lex["lexicon_majority"] = majority(row) FOR EACH row of lex


SAVE lex WITHOUT lexicon_text as outputs/lexicon_results.csv
DISPLAY "Saved outputs/lexicon_results.csv"

SET dist = a table with, for each method (VADER, TextBlob, AFINN, Majority vote):
    the % of comments labelled negative, neutral, positive (1 decimal)

DISPLAY "Label distribution (% of comments):"
DISPLAY dist


(cell 35)
DISPLAY 8 random comments (random_state = 7) with their text and every score and label
```

## What it does
Applies all three lexicons to every comment's `lexicon_text` (the lightly cleaned English text), then saves the **Task 3 deliverable**.

## Line by line
| Code | Meaning |
|---|---|
| `SentimentIntensityAnalyzer()` | Creates the VADER analyzer. |
| `Afinn(emoticons=True)` | AFINN, also scoring emoticons like `:)`. |
| `vader.polarity_scores` | Returns `{neg, neu, pos, compound}`. `neg/neu/pos` = proportion of the text in each class; **`compound`** = overall score −1 to +1. |
| `.apply(pd.Series)` | Splits the dict into 4 columns. |
| `to_label(s, 0.05)` | VADER label with the ±0.05 cut-off. |
| `TextBlob(text).sentiment.polarity` | −1 to +1; TextBlob mostly scores **adjectives**. |
| `.sentiment.subjectivity` | 0 = objective/factual, 1 = opinion. |
| `afinn.score` | **Sum** of each word's score (−5 to +5); no upper limit. |
| `lex.apply(majority, axis=1)` | The majority vote (see `03_majority.md`); `axis=1` = run per **row**. |
| `.to_csv("outputs/lexicon_results.csv")` | Save everything except `lexicon_text`. |
| `dist = ...value_counts(normalize=True) * 100` | % of each label for each method. |
| cell 35 | 8 random example rows for the slides. |

## Results (all 2,988 comments)
| | VADER | TextBlob | AFINN | Majority |
|---|---|---|---|---|
| Negative | 39.8% | 24.5% | 42.3% | 37.3% |
| Neutral | 24.1% | 43.8% | 30.3% | 33.3% |
| Positive | 36.1% | 31.7% | 27.4% | 29.5% |

## Possible teacher questions
- **How does VADER handle "not good"?** It has rules for negation, `but`, CAPS, `!!!` and degree words ("very").
- **Why does TextBlob give so many neutrals?** It mostly scores adjectives. "All Trump's fault" has none → 0 → neutral.
