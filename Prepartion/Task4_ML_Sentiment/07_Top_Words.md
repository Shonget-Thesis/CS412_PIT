# Step 17 – What did Logistic Regression learn?

*Notebook: cell 46 · Task: Task 4 – ML-Based Sentiment Analysis*

## Code

```python
# What did Logistic Regression learn? Top words per class
lr = fitted["Logistic Regression"]
vocab = lr.named_steps["tfidf"].get_feature_names_out()
for i, cls in enumerate(lr.named_steps["clf"].classes_):
    top = np.argsort(lr.named_steps["clf"].coef_[i])[::-1][:12]
    print(f"{cls:9s}: " + ", ".join(vocab[top]))
```

## Pseudocode (plain English)

```text
GET the trained Logistic Regression model

GET the vocabulary
    (the word or word pair behind each TF-IDF column)

FOR EACH label (negative, neutral, positive):
    GET the weight of every word for this label
        (how strongly the word points to this label)

    FIND the 12 words with the highest weights

    DISPLAY the label and its top 12 words
```

## What it does
Shows the **12 words with the highest weight for each class**, i.e. what the model relies on. This makes the model **explainable**.

## Line by line
| Code | Meaning |
|---|---|
| `lr.named_steps["tfidf"].get_feature_names_out()` | The vocabulary: the word/bigram behind each feature column. |
| `lr.named_steps["clf"].coef_[i]` | The learned weight of every word for class `i`. |
| `np.argsort(...)[::-1][:12]` | Positions of the 12 largest weights (sort ascending, reverse, take 12). |

## Result
| Class | Top words |
|---|---|
| Negative | 😂 face_with_tears_of_joy, america, world, corrupt, trump, not, usa, politician, suffer |
| Neutral | buy, 🤷 person_shrugging, bicycle, oil, reduce, tax |
| Positive | good, president, pray, pbbm, god |

## Possible teacher questions
- **Interesting finding?** 😂 is the strongest **negative** word: here it means mockery, not joy. VADER treats it as positive, which is one reason the lexicons fail on this data.
