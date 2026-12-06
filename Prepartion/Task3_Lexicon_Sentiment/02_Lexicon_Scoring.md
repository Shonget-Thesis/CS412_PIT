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
LOAD the three lexicons: VADER, TextBlob, AFINN

SET the chart colors:
    - red for negative
    - gray for neutral
    - blue for positive


FOR EACH comment (lightly cleaned English text):

    VADER:
        GET the negative, neutral, and positive proportions
        GET the compound score (from -1 to +1)
        LABEL it using to_label(compound, 0.05)

    TextBlob:
        GET the polarity score (from -1 to +1)
        GET the subjectivity score (0 = fact, 1 = opinion)
        LABEL it using to_label(polarity)

    AFINN:
        GET the total of all word scores
        LABEL it using to_label(score)

    MAJORITY VOTE:
        LABEL it using majority (the label at least 2 lexicons agree on)

END FOR

SAVE all scores and labels as outputs/lexicon_results.csv

CREATE a table showing the % of negative, neutral, and positive
    for each method

DISPLAY the table


(cell 35) DISPLAY 8 random comments with all their scores (for the slide)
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
