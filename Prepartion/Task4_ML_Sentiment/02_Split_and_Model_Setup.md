# Step 16 – Train/test split, TF-IDF and the two models

*Notebook: cell 42 · Task: Task 4 – ML-Based Sentiment Analysis*

## Code

```python
from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.model_selection import GridSearchCV, StratifiedKFold, cross_val_predict, train_test_split
from sklearn.metrics import (accuracy_score, classification_report, confusion_matrix,
                             f1_score, precision_recall_fscore_support, ConfusionMatrixDisplay)

SEED = 42
X, y = data["processed_text"], data["label"]
train, test = train_test_split(data, test_size=0.2, stratify=y, random_state=SEED)
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)
TFIDF = dict(ngram_range=(1, 2), min_df=2, sublinear_tf=True)

models = {
    "Logistic Regression": (Pipeline([("tfidf", TfidfVectorizer(**TFIDF)),
                                      ("clf", LogisticRegression(class_weight="balanced", max_iter=2000, random_state=SEED))]),
                            {"clf__C": [0.3, 1, 3, 10]}),
    "Multinomial Naive Bayes": (Pipeline([("tfidf", TfidfVectorizer(**TFIDF)), ("clf", MultinomialNB())]),
                                {"clf__alpha": [0.05, 0.1, 0.3, 1.0]}),
}
```

## Pseudocode (plain English)

```text
IMPORT the scikit-learn tools:
    DummyClassifier, TfidfVectorizer, LogisticRegression, MultinomialNB, Pipeline,
    GridSearchCV, StratifiedKFold, cross_val_predict, train_test_split,
    and the metric functions

SET SEED = 42   (so every random step gives the same result each run)

SET X = data["processed_text"]   (the input)
SET y = data["label"]            (the correct answer)

SET train, test = SPLIT data into 80% train (400) and 20% test (100),
                  keeping the same % of each label in both (stratify = y)

SET cv = 5-fold cross-validation, shuffled,
         keeping the same % of each label in each fold

SET TFIDF = the TF-IDF settings:
    - ngram_range = (1, 2)   single words AND word pairs
    - min_df = 2             ignore words found in fewer than 2 comments
    - sublinear_tf = True    use 1 + log(count) instead of the raw count


SET models = a dictionary with two entries:

    "Logistic Regression":
        - pipeline: TfidfVectorizer(TFIDF) -> LogisticRegression
                    (class_weight = "balanced", max_iter = 2000)
        - settings to try: C = 0.3, 1, 3, 10

    "Multinomial Naive Bayes":
        - pipeline: TfidfVectorizer(TFIDF) -> MultinomialNB
        - settings to try: alpha = 0.05, 0.1, 0.3, 1.0
```

## What it does
Splits the data, and defines the two ML **pipelines** with the settings to try.

## Line by line
| Code | Meaning |
|---|---|
| `SEED = 42` | Fixed random seed, so the results are **reproducible**. |
| `X, y = data["processed_text"], data["label"]` | `X` = input text, `y` = correct label. |
| `train_test_split(data, test_size=0.2, stratify=y, ...)` | **80% train (400) / 20% test (100)**. `stratify=y` keeps the same 73/20/7 class mix in both parts. |
| `StratifiedKFold(n_splits=5, shuffle=True)` | 5-fold cross-validation that also keeps the class mix in each fold. |
| `TFIDF = dict(ngram_range=(1, 2), min_df=2, sublinear_tf=True)` | TF-IDF settings, see below. |
| `Pipeline([("tfidf", ...), ("clf", ...)])` | Chains *text → TF-IDF vectors → classifier* into one object, so `fit`/`predict` do both steps. The vectorizer only learns its vocabulary from training data (**no data leakage**). |
| `LogisticRegression(class_weight="balanced", max_iter=2000)` | Gives rare classes (positive = 7%) more weight; `max_iter` gives the solver enough steps to converge. |
| `MultinomialNB()` | Naive Bayes for word counts / TF-IDF. |
| `{"clf__C": [0.3, 1, 3, 10]}` | Values of **C** to try (`clf__` = "the `clf` step's parameter"). |
| `{"clf__alpha": [0.05, 0.1, 0.3, 1.0]}` | Values of Naive Bayes' **alpha** to try. |

## Key concepts
**TF-IDF (Term Frequency × Inverse Document Frequency)** turns each comment into a vector of numbers. A word gets a high weight when it is frequent **in this comment** but rare **across all comments**. So "corrupt" weighs more than "philippines", which is in almost every comment.
- `ngram_range=(1, 2)`: single words **and** word pairs ("not good", "oil price")
- `min_df=2`: ignore words that appear in only 1 comment (noise, typos)
- `sublinear_tf=True`: use 1 + log(count), so a word repeated 10 times doesn't dominate
- Result: about **720 features** from 400 training comments

**Logistic Regression:** learns a weight per word for each class; the class with the highest weighted sum wins (softmax). **C** = inverse regularisation: small C = simpler model (less overfitting).

**Multinomial Naive Bayes:** uses Bayes' theorem with word probabilities, assuming words are independent. **alpha** = smoothing, so an unseen word doesn't give probability 0.
