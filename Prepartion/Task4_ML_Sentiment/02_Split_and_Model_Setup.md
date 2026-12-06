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
LOAD the scikit-learn tools

SET the random seed to 42
    (so the results are the same every time)

SET X = the cleaned text (the input)
SET y = the manual label (the correct answer)

SPLIT the 500 comments into:
    - 80% for training (400 comments)
    - 20% for testing (100 comments)
    (both parts keep the same % of each label)

PREPARE 5-fold cross-validation
    (also keeping the same % of each label in each fold)

SET the TF-IDF settings:
    - use single words AND pairs of words
    - ignore words that appear in fewer than 2 comments
    - use the log of word counts (so repeated words don't dominate)


CREATE MODEL 1: Logistic Regression
    - Step 1: turn text into TF-IDF numbers
    - Step 2: Logistic Regression (gives extra weight to rare labels)
    - Settings to try: C = 0.3, 1, 3, 10

CREATE MODEL 2: Multinomial Naive Bayes
    - Step 1: turn text into TF-IDF numbers
    - Step 2: Naive Bayes
    - Settings to try: alpha = 0.05, 0.1, 0.3, 1.0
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
