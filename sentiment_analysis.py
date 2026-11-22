"""
CS 413 - Affective Computing | Final Project: Sentiment Analysis
Domain: the 2026 Philippine fuel crisis and transport strikes (YouTube comments)

Full pipeline (all files are written to ./outputs):
    Task 1  task1_collect_comments.py   -> raw_comments.csv        (text only, no names / IDs)
    Task 2  task2_translate_comments.py -> translated_comments.csv (Tagalog etc. -> English)
    ---- this script ----
    Task 2  cleaned_comments.csv    - cleaning, tokenization, stopwords, lemmatization
    Task 3  lexicon_results.csv     - VADER, TextBlob, AFINN (+ charts)
    Task 4  ml_results.txt          - TF-IDF + Logistic Regression / Naive Bayes
            confusion_matrix.png
    Task 5  comparison numbers + charts used in README.md

Inputs:
    outputs/translated_comments.csv - output of task2_translate_comments.py
    labeled_sample.csv              - 500 comments with a manual sentiment label (gold standard)

Run:  python sentiment_analysis.py
"""
import os
import re

import emoji
import matplotlib
import nltk
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from afinn import Afinn
from nltk.corpus import stopwords, wordnet
from nltk.stem import WordNetLemmatizer
from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, classification_report, confusion_matrix,
                             f1_score, precision_recall_fscore_support)
from sklearn.model_selection import GridSearchCV, StratifiedKFold, cross_val_predict, train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from textblob import TextBlob
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "outputs")
INPUT_FILE = os.path.join(OUT, "translated_comments.csv")
LABELS_FILE = os.path.join(HERE, "labeled_sample.csv")
CHARTS = os.path.join(OUT, "charts")
os.makedirs(CHARTS, exist_ok=True)

SEED = 42
LABELS = ["negative", "neutral", "positive"]
# Diverging scheme: red = negative, gray midpoint = neutral, blue = positive
COLORS = {"negative": "#d0453a", "neutral": "#b5b4ad", "positive": "#2a78d6"}
INK, MUTED, GRID = "#2b2b29", "#6b6a64", "#e6e5e0"

for pkg in ["punkt", "punkt_tab", "stopwords", "wordnet", "omw-1.4",
            "averaged_perceptron_tagger", "averaged_perceptron_tagger_eng"]:
    nltk.download(pkg, quiet=True)

plt.rcParams.update({
    "figure.facecolor": "#fcfcfb", "axes.facecolor": "#fcfcfb", "savefig.facecolor": "#fcfcfb",
    "axes.edgecolor": GRID, "axes.labelcolor": INK, "text.color": INK,
    "xtick.color": MUTED, "ytick.color": MUTED, "axes.spines.top": False,
    "axes.spines.right": False, "font.size": 10, "axes.titleweight": "bold",
})


# ----------------------------------------------------------------------------------
# Load the translated dataset (Task 1 + translation are done by the task1/task2 scripts)
# ----------------------------------------------------------------------------------
def load_comments():
    df = pd.read_csv(INPUT_FILE)
    df["text_en"] = df["text_en"].fillna("").astype(str)
    print(f"Loaded {len(df)} comments from {df['video_id'].nunique()} videos "
          f"({df['translated'].sum()} machine-translated to English)")
    return df


# ----------------------------------------------------------------------------------
# Task 2 - Preprocessing
# ----------------------------------------------------------------------------------
HANDLE = re.compile(r"(?<![\w@])@[A-Za-z][\w.\-]{2,}")   # @username (not @2:56 timestamps)
URL = re.compile(r"https?://\S+|www\.\S+")
# Negations and contrast words carry sentiment ("not good"), so they are kept.
KEEP = {"no", "not", "nor", "never", "against", "but", "very", "too", "only", "don", "won"}
STOPWORDS = set(stopwords.words("english")) - KEEP
LEMMATIZER = WordNetLemmatizer()
POS_MAP = {"J": wordnet.ADJ, "V": wordnet.VERB, "N": wordnet.NOUN, "R": wordnet.ADV}


def light_clean(text):
    """For the lexicons: remove URLs/@user and extra spaces, but KEEP case, punctuation
    and emojis - VADER uses CAPS, '!!!' and emojis as intensity cues."""
    text = HANDLE.sub(" ", URL.sub(" ", text)).replace("@user", " ")
    return " ".join(text.split())


def full_clean(text):
    """For ML: lowercase, no URLs, no numbers, no punctuation. Emojis become words
    (e.g. 😂 -> emoji_face_with_tears_of_joy) so the model can learn what they mean."""
    text = HANDLE.sub(" ", URL.sub(" ", text)).replace("@user", " ")
    text = emoji.demojize(text, delimiters=(" emoji_", " "))
    text = text.lower().replace("’", "'")
    text = re.sub(r"n't\b", " not", text)            # don't -> do not, can't -> ca not
    text = re.sub(r"[^a-z_\s]", " ", text)           # punctuation, digits, other symbols
    return " ".join(text.split())


def lemmatize(tokens):
    tagged = nltk.pos_tag(tokens)
    return [LEMMATIZER.lemmatize(w, POS_MAP.get(tag[0], wordnet.NOUN)) for w, tag in tagged]


def task2_preprocess(raw):
    df = raw[["comment_no", "video_id", "text_en"]].copy()
    df["lexicon_text"] = df["text_en"].map(light_clean)
    df["clean_text"] = df["text_en"].map(full_clean)
    df["tokens"] = df["clean_text"].map(nltk.word_tokenize)
    df["tokens_no_stop"] = df["tokens"].map(lambda ts: [t for t in ts if t not in STOPWORDS and len(t) > 1])
    df["lemmas"] = df["tokens_no_stop"].map(lemmatize)
    df["processed_text"] = df["lemmas"].map(" ".join)
    df["n_tokens"] = df["lemmas"].map(len)

    before = len(df)
    df = df[df["lexicon_text"].str.strip() != ""].reset_index(drop=True)   # nothing left to analyse
    for col in ["tokens", "tokens_no_stop", "lemmas"]:
        df[col] = df[col].map(" ".join)

    df.to_csv(os.path.join(OUT, "cleaned_comments.csv"), index=False, encoding="utf-8-sig")
    print(f"[Task 2] cleaned_comments.csv: {len(df)} comments ({before - len(df)} empty removed)")
    print("         example:", df.loc[df['n_tokens'].between(6, 12)].iloc[0][["text_en", "processed_text"]].to_dict())
    return df


# ----------------------------------------------------------------------------------
# Task 3 - Lexicon-based sentiment
# ----------------------------------------------------------------------------------
def to_label(score, threshold=0.0):
    return "positive" if score > threshold else "negative" if score < -threshold else "neutral"


def majority(row):
    votes = pd.Series([row["vader_label"], row["textblob_label"], row["afinn_label"]]).value_counts()
    return votes.index[0] if votes.iloc[0] >= 2 else "neutral"


def task3_lexicons(clean):
    vader, afinn = SentimentIntensityAnalyzer(), Afinn(emoticons=True)
    res = clean[["comment_no", "video_id", "text_en", "lexicon_text"]].copy()

    v = res["lexicon_text"].map(vader.polarity_scores).apply(pd.Series)
    res[["vader_neg", "vader_neu", "vader_pos", "vader_compound"]] = v[["neg", "neu", "pos", "compound"]]
    res["vader_label"] = res["vader_compound"].map(lambda s: to_label(s, 0.05))   # VADER authors' cut-off

    blobs = res["lexicon_text"].map(TextBlob)
    res["textblob_polarity"] = blobs.map(lambda b: b.sentiment.polarity)
    res["textblob_subjectivity"] = blobs.map(lambda b: b.sentiment.subjectivity)
    res["textblob_label"] = res["textblob_polarity"].map(to_label)

    res["afinn_score"] = res["lexicon_text"].map(afinn.score)
    res["afinn_label"] = res["afinn_score"].map(to_label)

    res["lexicon_majority"] = res.apply(majority, axis=1)
    res = res.drop(columns="lexicon_text")
    res.to_csv(os.path.join(OUT, "lexicon_results.csv"), index=False, encoding="utf-8-sig")

    dist = pd.DataFrame({m: res[f"{m}_label"].value_counts(normalize=True)
                         for m in ["vader", "textblob", "afinn"]}).reindex(LABELS).fillna(0)
    print("[Task 3] lexicon_results.csv - label distribution (%):")
    print((dist * 100).round(1).to_string())

    plot_score_histograms(res)
    plot_agreement(res)
    return res


# ----------------------------------------------------------------------------------
# Task 4 - Machine learning (TF-IDF + Logistic Regression / Naive Bayes)
# ----------------------------------------------------------------------------------
def build_models():
    tfidf = dict(ngram_range=(1, 2), min_df=2, sublinear_tf=True)
    lr = Pipeline([("tfidf", TfidfVectorizer(**tfidf)),
                   ("clf", LogisticRegression(class_weight="balanced", max_iter=2000, random_state=SEED))])
    nb = Pipeline([("tfidf", TfidfVectorizer(**tfidf)), ("clf", MultinomialNB())])
    return {
        "Logistic Regression": (lr, {"clf__C": [0.3, 1, 3, 10]}),
        "Multinomial Naive Bayes": (nb, {"clf__alpha": [0.05, 0.1, 0.3, 1.0]}),
    }


def scores(y_true, y_pred):
    p, r, f, _ = precision_recall_fscore_support(y_true, y_pred, labels=LABELS, average="macro", zero_division=0)
    return {"accuracy": accuracy_score(y_true, y_pred), "precision": p, "recall": r, "f1": f,
            "weighted_f1": f1_score(y_true, y_pred, labels=LABELS, average="weighted", zero_division=0)}


def task4_ml(clean, lex):
    gold = pd.read_csv(LABELS_FILE)[["comment_no", "label"]]
    data = gold.merge(clean[["comment_no", "processed_text"]], on="comment_no") \
               .merge(lex[["comment_no", "vader_label", "textblob_label", "afinn_label", "lexicon_majority"]],
                      on="comment_no")
    X, y = data["processed_text"], data["label"]
    train, test = train_test_split(data, test_size=0.2, stratify=y, random_state=SEED)
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)

    lines, test_preds, cv_scores, fitted = [], {}, {}, {}
    add = lines.append
    add("=" * 78)
    add("CS 413 FINAL PROJECT - ML-BASED SENTIMENT ANALYSIS RESULTS")
    add("Domain: Philippine fuel crisis & transport strikes (YouTube comments)")
    add("=" * 78)
    add(f"Labelled comments (gold standard): {len(data)}   "
        + ", ".join(f"{k}={v}" for k, v in y.value_counts().items()))
    add(f"Train / test split: {len(train)} / {len(test)} (stratified 80/20, random_state={SEED})")
    add("Features: TF-IDF on lemmatized text, unigrams + bigrams, min_df=2, sublinear tf")
    add("Hyper-parameters chosen by 5-fold grid search on the TRAINING set only (scoring = macro F1)")
    add("")

    # Baseline: always predict the most common class
    dummy = DummyClassifier(strategy="most_frequent").fit(train["processed_text"], train["label"])
    test_preds["Majority baseline"] = dummy.predict(test["processed_text"])

    for name, (pipe, grid) in build_models().items():
        search = GridSearchCV(pipe, grid, scoring="f1_macro", cv=cv, n_jobs=-1)
        search.fit(train["processed_text"], train["label"])
        model = search.best_estimator_
        fitted[name] = model
        pred = model.predict(test["processed_text"])
        test_preds[name] = pred
        cv_pred = cross_val_predict(model, X, y, cv=cv)    # all 500, every comment predicted once
        cv_scores[name] = scores(y, cv_pred)

        n_features = len(model.named_steps["tfidf"].vocabulary_)
        add("-" * 78)
        add(f"{name.upper()}   best params: {search.best_params_}   TF-IDF features: {n_features}")
        add("-" * 78)
        s = scores(test["label"], pred)
        add(f"Test accuracy: {s['accuracy']:.3f}   macro precision: {s['precision']:.3f}   "
            f"macro recall: {s['recall']:.3f}   macro F1: {s['f1']:.3f}")
        add("")
        add(classification_report(test["label"], pred, labels=LABELS, digits=3, zero_division=0))
        cm = confusion_matrix(test["label"], pred, labels=LABELS)
        add("Confusion matrix (rows = true, columns = predicted):")
        add(pd.DataFrame(cm, index=[f"true {l}" for l in LABELS], columns=[f"pred {l}" for l in LABELS]).to_string())
        add("")

    # Lexicons are scored on the very same test comments (and on all 500)
    for m, col in [("VADER", "vader_label"), ("TextBlob", "textblob_label"),
                   ("AFINN", "afinn_label"), ("Lexicon majority vote", "lexicon_majority")]:
        test_preds[m] = test[col].values
        cv_scores[m] = scores(y, data[col])

    add("=" * 78)
    add(f"COMPARISON ON THE SAME HELD-OUT TEST SET (n={len(test)})")
    add("=" * 78)
    table = pd.DataFrame({m: scores(test["label"], p) for m, p in test_preds.items()}).T
    add(table.round(3).to_string())
    add("")
    add("=" * 78)
    add(f"ROBUSTNESS CHECK ON ALL {len(data)} LABELLED COMMENTS")
    add("ML = 5-fold cross-validated predictions; lexicons need no training")
    add("=" * 78)
    cv_table = pd.DataFrame(cv_scores).T
    add(cv_table.round(3).to_string())
    add("")

    best = max(fitted, key=lambda n: cv_scores[n]["f1"])
    add(f"BEST ML MODEL (highest cross-validated macro F1): {best}")
    add("Note: accuracy alone is misleading here - the majority baseline that always says")
    add("'negative' already reaches high accuracy, so macro F1 (each class weighted equally)")
    add("is the main metric used to rank the methods.")

    # Most informative words of the Logistic Regression model
    lr = fitted["Logistic Regression"]
    vocab = np.array(lr.named_steps["tfidf"].get_feature_names_out())
    coefs = lr.named_steps["clf"].coef_
    add("")
    add("Top words per class (Logistic Regression coefficients):")
    top_words = {}
    for i, cls in enumerate(lr.named_steps["clf"].classes_):
        idx = np.argsort(coefs[i])[::-1][:12]
        top_words[cls] = list(zip(vocab[idx], coefs[i][idx]))
        add(f"  {cls:9s}: " + ", ".join(vocab[idx]))

    with open(os.path.join(OUT, "ml_results.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("[Task 4] ml_results.txt written. Test-set comparison:")
    print(table.round(3).to_string())
    print("         5-fold / all-500 comparison:")
    print(cv_table.round(3).to_string())

    plot_confusion(test["label"], test_preds[best], best, os.path.join(OUT, "confusion_matrix.png"))
    plot_all_confusions(test["label"], test_preds)
    plot_top_words(top_words)

    # Apply the best model (re-trained on all 500 labels) to the whole dataset
    final = fitted[best].fit(X, y)
    pred = clean[["comment_no", "video_id", "text_en"]].copy()
    pred["ml_label"] = final.predict(clean["processed_text"])
    proba = final.predict_proba(clean["processed_text"])
    pred["ml_confidence"] = proba.max(axis=1).round(3)
    pred.to_csv(os.path.join(OUT, "ml_predictions.csv"), index=False, encoding="utf-8-sig")
    return data, pred, best, table, cv_table


# ----------------------------------------------------------------------------------
# Task 5 - Comparison charts
# ----------------------------------------------------------------------------------
def task5_compare(lex, pred, gold, best):
    dists = {
        "Manual labels\n(500 sample)": gold["label"],
        "VADER": lex["vader_label"],
        "TextBlob": lex["textblob_label"],
        "AFINN": lex["afinn_label"],
        f"ML ({'LogReg' if 'Logistic' in best else 'NB'})": pred["ml_label"],
    }
    pct = pd.DataFrame({k: v.value_counts(normalize=True) for k, v in dists.items()}).reindex(LABELS).fillna(0) * 100

    fig, ax = plt.subplots(figsize=(8.5, 4.2))
    left = np.zeros(len(pct.columns))
    for lab in LABELS:
        vals = pct.loc[lab].values
        ax.barh(pct.columns, vals, left=left, color=COLORS[lab], label=lab.capitalize(),
                edgecolor="#fcfcfb", linewidth=2, height=0.62)
        for i, (l, v) in enumerate(zip(left, vals)):
            if v >= 6:
                ax.text(l + v / 2, i, f"{v:.0f}%", ha="center", va="center",
                        color="white" if lab != "neutral" else INK, fontsize=9, fontweight="bold")
        left += vals
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.set_xlabel("Share of comments (%)")
    ax.set_title("Sentiment distribution: manual labels vs. each method", loc="left")
    ax.legend(ncol=3, loc="upper left", bbox_to_anchor=(0, -0.16), frameon=False)
    ax.tick_params(axis="y", length=0, colors=INK)
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(os.path.join(CHARTS, "sentiment_distribution.png"), dpi=160)
    plt.close(fig)

    # Per-video emotional distribution (best ML model, all comments)
    titles = {
        "CwsGTa_QZiM": "Sky News - Anger on streets", "VavXBDH7N0w": "BBC - '45 days of fuel left'",
        "WeQSKsZuhmI": "CGTN - National energy emergency", "ltm23zexfHk": "BBC - How PH is reacting",
        "CRU2RoTSFVA": "News Loop - Diplomatic wins",
    }
    top = pred[pred["video_id"].isin(titles)]
    vt = pd.crosstab(top["video_id"].map(titles), top["ml_label"], normalize="index").reindex(columns=LABELS).fillna(0) * 100
    counts = top["video_id"].map(titles).value_counts()
    vt = vt.loc[counts.index]
    fig, ax = plt.subplots(figsize=(8.5, 3.8))
    left = np.zeros(len(vt))
    for lab in LABELS:
        ax.barh([f"{t}  (n={counts[t]})" for t in vt.index], vt[lab], left=left, color=COLORS[lab],
                label=lab.capitalize(), edgecolor="#fcfcfb", linewidth=2, height=0.62)
        for i, (l, v) in enumerate(zip(left, vt[lab])):
            if v >= 7:
                ax.text(l + v / 2, i, f"{v:.0f}%", ha="center", va="center",
                        color="white" if lab != "neutral" else INK, fontsize=9, fontweight="bold")
        left += vt[lab].values
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.set_xlabel("Share of comments (%)")
    ax.set_title("Predicted sentiment by source video (ML model)", loc="left")
    ax.legend(ncol=3, loc="upper left", bbox_to_anchor=(0, -0.18), frameon=False)
    ax.tick_params(axis="y", length=0, colors=INK)
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(os.path.join(CHARTS, "sentiment_by_video.png"), dpi=160)
    plt.close(fig)
    print("[Task 5] charts written to outputs/charts/")
    print((pct.round(1)).to_string())


# ----------------------------------------------------------------------------------
# Chart helpers
# ----------------------------------------------------------------------------------
def plot_score_histograms(res):
    fig, axes = plt.subplots(1, 3, figsize=(11, 3.4))
    specs = [("vader_compound", "VADER compound (-1 to 1)", 0.05),
             ("textblob_polarity", "TextBlob polarity (-1 to 1)", 0.0),
             ("afinn_score", "AFINN score (sum of word scores)", 0.0)]
    for ax, (col, title, thr) in zip(axes, specs):
        vals = res[col].clip(-20, 20) if col == "afinn_score" else res[col]
        bins = np.linspace(vals.min(), vals.max(), 31)
        ax.hist(vals[vals < -thr], bins=bins, color=COLORS["negative"], edgecolor="#fcfcfb", linewidth=1)
        ax.hist(vals[vals.abs() <= thr], bins=bins, color=COLORS["neutral"], edgecolor="#fcfcfb", linewidth=1)
        ax.hist(vals[vals > thr], bins=bins, color=COLORS["positive"], edgecolor="#fcfcfb", linewidth=1)
        ax.set_title(title, loc="left", fontsize=10)
        ax.set_ylabel("Comments")
        ax.grid(axis="y", color=GRID, linewidth=0.8)
        ax.set_axisbelow(True)
    fig.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=COLORS[l]) for l in LABELS],
               labels=[l.capitalize() for l in LABELS], ncol=3, loc="lower center", frameon=False)
    fig.suptitle("Lexicon polarity score distributions", x=0.01, ha="left", fontweight="bold")
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    fig.savefig(os.path.join(CHARTS, "lexicon_score_histograms.png"), dpi=160)
    plt.close(fig)


def plot_agreement(res):
    names = {"vader_label": "VADER", "textblob_label": "TextBlob", "afinn_label": "AFINN"}
    m = pd.DataFrame(index=names.values(), columns=names.values(), dtype=float)
    for a, na in names.items():
        for b, nb in names.items():
            m.loc[na, nb] = (res[a] == res[b]).mean() * 100
    fig, ax = plt.subplots(figsize=(4.6, 3.8))
    im = ax.imshow(m.values, cmap="Blues", vmin=0, vmax=100)
    ax.set_xticks(range(3), m.columns)
    ax.set_yticks(range(3), m.index)
    for i in range(3):
        for j in range(3):
            ax.text(j, i, f"{m.iloc[i, j]:.0f}%", ha="center", va="center",
                    color="white" if m.iloc[i, j] > 60 else INK, fontweight="bold")
    ax.set_title("How often the lexicons agree", loc="left")
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0)
    fig.colorbar(im, ax=ax, fraction=0.046, label="% same label")
    fig.tight_layout()
    fig.savefig(os.path.join(CHARTS, "lexicon_agreement.png"), dpi=160)
    plt.close(fig)


def draw_cm(ax, y_true, y_pred, title):
    cm = confusion_matrix(y_true, y_pred, labels=LABELS)
    ax.imshow(cm, cmap="Blues")
    ax.set_xticks(range(3), [l.capitalize() for l in LABELS])
    ax.set_yticks(range(3), [l.capitalize() for l in LABELS])
    ax.set_xlabel("Predicted")
    ax.set_ylabel("Actual (manual label)")
    for i in range(3):
        for j in range(3):
            ax.text(j, i, cm[i, j], ha="center", va="center", fontweight="bold",
                    color="white" if cm[i, j] > cm.max() * 0.55 else INK)
    ax.set_title(title, loc="left", fontsize=10)
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0)


def plot_confusion(y_true, y_pred, name, path):
    fig, ax = plt.subplots(figsize=(5, 4.2))
    acc = accuracy_score(y_true, y_pred)
    f1 = f1_score(y_true, y_pred, labels=LABELS, average="macro")
    draw_cm(ax, y_true, y_pred, f"{name}\nTest set n={len(y_true)}  |  accuracy {acc:.2f}  |  macro F1 {f1:.2f}")
    fig.tight_layout()
    fig.savefig(path, dpi=160)
    plt.close(fig)


def plot_all_confusions(y_true, preds):
    names = [n for n in preds if n != "Majority baseline"]
    fig, axes = plt.subplots(2, 3, figsize=(13, 8.4))
    for ax, n in zip(axes.flat, names):
        f1 = f1_score(y_true, preds[n], labels=LABELS, average="macro")
        draw_cm(ax, y_true, preds[n], f"{n}  (macro F1 {f1:.2f})")
    for ax in axes.flat[len(names):]:
        ax.axis("off")
    fig.suptitle(f"Confusion matrices on the same held-out test set (n={len(y_true)})",
                 x=0.01, ha="left", fontweight="bold")
    fig.tight_layout()
    fig.savefig(os.path.join(CHARTS, "confusion_matrices_all_methods.png"), dpi=160)
    plt.close(fig)


def plot_top_words(top_words):
    fig, axes = plt.subplots(1, 3, figsize=(12, 4.2))
    for ax, cls in zip(axes, LABELS):
        words, w = zip(*top_words[cls][:10])
        words = [x.replace("emoji_", "emoji: ") for x in words]
        ax.barh(words[::-1], w[::-1], color=COLORS[cls], height=0.6)
        ax.set_title(f"{cls.capitalize()}", loc="left")
        ax.tick_params(axis="y", length=0, colors=INK)
        ax.grid(axis="x", color=GRID, linewidth=0.8)
        ax.set_axisbelow(True)
        ax.set_xlabel("LogReg coefficient")
    fig.suptitle("Words the Logistic Regression model relies on most", x=0.01, ha="left", fontweight="bold")
    fig.tight_layout()
    fig.savefig(os.path.join(CHARTS, "top_words_per_class.png"), dpi=160)
    plt.close(fig)


def main():
    raw = load_comments()
    clean = task2_preprocess(raw)
    lex = task3_lexicons(clean)
    gold, pred, best, _, _ = task4_ml(clean, lex)
    task5_compare(lex, pred, gold, best)
    print("\nDone. All deliverables are in", OUT)


if __name__ == "__main__":
    main()
