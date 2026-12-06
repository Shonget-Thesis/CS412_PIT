# Step 18 – Where VADER and humans disagree

*Notebook: cell 50 · Task: Task 5 – Comparative Analysis*

## Code

```python
# Where VADER and the humans disagree most: negative comments VADER called positive
check = data.merge(lex[["comment_no", "text_en", "vader_compound"]], on="comment_no")
wrong = check[(check["label"] == "negative") & (check["vader_label"] == "positive")]
print(f"{len(wrong)} of {(check['label'] == 'negative').sum()} negative comments were scored POSITIVE by VADER\n")
wrong[["text_en", "vader_compound"]].sample(8, random_state=1)
```

## Pseudocode (plain English)

```text
SET check = data JOINED with lex's text_en and vader_compound (matched by comment_no)

SET wrong = the rows of check where:
    - label (the manual label) = "negative"
    - AND vader_label = "positive"

DISPLAY "<number of wrong> of <number of negative> negative comments
         were scored POSITIVE by VADER"
    (result: 125 of 365)

DISPLAY 8 random rows of wrong (random_state = 1): text_en and vader_compound
```

## What it does
Finds comments that humans labelled **negative** but VADER scored **positive**, which shows *why* the lexicons fail.

| Code | Meaning |
|---|---|
| `data.merge(lex[...], on="comment_no")` | Adds the English text and VADER score to the labelled data. |
| `(label == "negative") & (vader_label == "positive")` | The disagreement cases. |
| `.sample(8, random_state=1)` | 8 examples to show. |

## Result
**125 of 365** negative comments were scored positive by VADER.

## Why (Q2: why did lexicons differ from ML?)
1. **Sarcasm:** "Thank you US and Israel", "Trump will fix everything 🎉". Positive words, negative meaning.
2. **Positive words in negative sentences:** "Just like America, PH is run by crooks" ("like" is positive for VADER).
3. **Domain vocabulary:** "puppet", "lapdog", "vassal" are insults here but unknown to general lexicons; "help", "friend", "ally" are read as positive even in mocking questions.
4. **Emojis change meaning:** VADER reads 😂 as joy; in this data it means mockery.

ML learns these patterns **from the labelled data**. Lexicons only count words.
