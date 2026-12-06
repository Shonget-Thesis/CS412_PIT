# Step 12 – The full preprocessing pipeline

*Notebook: cells 29–31 · Task: Task 2 – Preprocessing*

## Code

```python
URL = re.compile(r"https?://\S+|www\.\S+")
HANDLE = re.compile(r"(?<![\w@])@[A-Za-z][\w.\-]{2,}")
KEEP = {"no", "not", "nor", "never", "against", "but", "very", "too", "only", "don", "won"}
STOPWORDS = set(stopwords.words("english")) - KEEP
LEMMATIZER = WordNetLemmatizer()
POS_MAP = {"J": wordnet.ADJ, "V": wordnet.VERB, "N": wordnet.NOUN, "R": wordnet.ADV}

# def light_clean(...)  ->  explained in its own file

# def full_clean(...)  ->  explained in its own file

# def lemmatize(...)  ->  explained in its own file

clean = final[["comment_no", "video_id", "text_en"]].copy()
clean["lexicon_text"] = clean["text_en"].map(light_clean)
clean["clean_text"] = clean["text_en"].map(full_clean)
clean["tokens"] = clean["clean_text"].map(nltk.word_tokenize)
clean["tokens_no_stop"] = clean["tokens"].map(lambda ts: [t for t in ts if t not in STOPWORDS and len(t) > 1])
clean["lemmas"] = clean["tokens_no_stop"].map(lemmatize)
clean["processed_text"] = clean["lemmas"].map(" ".join)
clean["n_tokens"] = clean["lemmas"].map(len)
clean = clean[clean["lexicon_text"].str.strip() != ""].reset_index(drop=True)

# TASK 2 DELIVERABLE
out = clean.copy()
for col in ["tokens", "tokens_no_stop", "lemmas"]:
    out[col] = out[col].map(" ".join)
out.to_csv("outputs/cleaned_comments.csv", index=False, encoding="utf-8-sig")
print(f"Saved {len(out):,} comments -> outputs/cleaned_comments.csv")

# --- cell 30 ---
# Screenshot this for the "Preprocessing" slide: one comment through every stage
example = clean[clean["n_tokens"].between(8, 14)].iloc[3]
pd.DataFrame({"stage": ["1. original (English)", "2. cleaned", "3. tokens", "4. stopwords removed", "5. lemmatized"],
              "result": [example.text_en, example.clean_text, example.tokens, example.tokens_no_stop, example.lemmas]})

# --- cell 31 ---
# Emojis become features too (useful for the ML model)
clean.loc[clean["clean_text"].str.contains("emoji_"), ["text_en", "processed_text"]].head(5)
```

## Pseudocode (plain English)

```text
CREATE a list of words to keep (no, not, never, but, very, ...)

CREATE the stopword list without those words

COPY the translated comments (clean)

FOR EACH comment:
    LIGHT CLEAN the text (for the lexicons)
    FULL CLEAN the text
    SPLIT it into words
    REMOVE the stopwords
    LEMMATIZE the words
    JOIN the words back into text (for the ML model)
    COUNT the words

REMOVE empty comments

SAVE the table as cleaned_comments.csv

DISPLAY one example at every stage

DISPLAY examples of emojis converted into words
```

## What it does
Runs every stage on every comment and saves the **Task 2 deliverable** `outputs/cleaned_comments.csv`.

## The stages (one column each)
| Column | Stage | Example |
|---|---|---|
| `text_en` | original (English) | `You're right, you stopped driving. Don't go back to the train to avoid traffic.` |
| `lexicon_text` | `light_clean` → used by the **lexicons** | (almost unchanged) |
| `clean_text` | `full_clean` | `you re right you stopped driving do not go back to the train to avoid traffic` |
| `tokens` | `nltk.word_tokenize` (**tokenization**) | `[you, re, right, you, stopped, ...]` |
| `tokens_no_stop` | **stopword removal** (and 1-letter words) | `[right, stopped, driving, not, go, back, train, avoid, traffic]` |
| `lemmas` | `lemmatize` (**lemmatization**) | `[right, stop, drive, not, go, back, train, avoid, traffic]` |
| `processed_text` | lemmas joined → used by the **ML model** | `right stop drive not go back train avoid traffic` |

## Important lines
| Code | Meaning |
|---|---|
| `KEEP = {"no", "not", "never", "but", "very", ...}` | Words removed from the stopword list, i.e. **kept in the text**. |
| `STOPWORDS = set(stopwords.words("english")) - KEEP` | NLTK's English stopwords minus the ones we keep. |
| `t not in STOPWORDS and len(t) > 1` | Drop stopwords and single letters. |
| `clean[clean["lexicon_text"].str.strip() != ""]` | Drop comments that became empty. |
| `out[col].map(" ".join)` | Lists → text so they save neatly in the CSV. |
| cell 30 | Picks one example comment and shows it through every stage (for the slide). |
| cell 31 | Shows comments whose emojis became `emoji_...` words. |

## Possible teacher questions
- **Why keep "not"?** Removing it would turn "not good" into "good", flipping the sentiment.
- **Why two versions of the text?** Lexicons need case, punctuation and emojis for intensity; the ML model needs clean, normalised words so that "Price", "prices!!" and "price" count as one feature.
