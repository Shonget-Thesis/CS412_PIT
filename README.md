# Sentiment Analysis of Public Reactions to the 2026 Philippine Fuel Crisis

**CS 413 – CS Elective 2 (Affective Computing) · Week 14 Final Project**
1st Semester, S.Y. 2025–2026

| | |
|---|---|
| **Topic** | Public sentiment on the Philippine fuel crisis, the national energy emergency and transport strikes (YouTube comments) |
| **Group members** | _fill in (4 members)_ |
| **Course & section** | _fill in_ |
| **Instructor** | _fill in_ |

This project collects **2,992 public YouTube comments** about the 2026 Philippine fuel crisis and measures their sentiment in two ways:

1. **lexicon-based methods**: VADER, TextBlob and AFINN
2. **machine learning**: TF-IDF with Logistic Regression and Naive Bayes

The two are then compared against 500 manually labelled comments. Below, every question in the project brief is answered, and every design choice is explained.

---

## Contents

1. [Project files](#1-project-files)
2. [How to run](#2-how-to-run)
3. [Task 1 – Data collection](#3-task-1--data-collection)
4. [Task 2 – Preprocessing](#4-task-2--preprocessing)
5. [Task 3 – Lexicon-based sentiment](#5-task-3--lexicon-based-sentiment)
6. [Task 4 – ML-based sentiment](#6-task-4--ml-based-sentiment)
7. [Task 5 – Comparative analysis (the four questions)](#7-task-5--comparative-analysis)
8. [Why these choices?](#8-why-these-choices)
9. [Challenges and limitations](#9-challenges-and-limitations)
10. [Conclusion and relation to affective computing](#10-conclusion-and-relation-to-affective-computing)
11. [Task 6 – Presentation outline](#11-task-6--presentation-outline)
12. [References](#12-references)

---

## 1. Project files

| File | Task | What it is |
|---|---|---|
| [Sentiment_Analysis_Fuel_Crisis.ipynb](Sentiment_Analysis_Fuel_Crisis.ipynb) | 1 – 5 | **Main notebook (Google Colab).** Every step, with code, explanations and **🎤 presentation notes** |
| [task1_collect_comments.py](task1_collect_comments.py) | 1 | Collects comments through the YouTube Data API v3 (script version of notebook Steps 1 – 6) |
| [task2_translate_comments.py](task2_translate_comments.py) | 2 | Detects each comment's language and translates non-English comments offline with NLLB-200 |
| [sentiment_analysis.py](sentiment_analysis.py) | 2 – 5 | Preprocessing, lexicons, ML, evaluation and all charts |
| [labeled_sample.csv](labeled_sample.csv) | 4 | 500 randomly sampled comments with a manual sentiment label (the ground truth) |
| **Deliverables in [outputs/](outputs/)** | | |
| [raw_comments.csv](outputs/raw_comments.csv) | 1 | 2,992 raw comments: text, timestamp, likes and source video. **No names or IDs** |
| [translated_comments.csv](outputs/translated_comments.csv) | 2 | 2,988 comments (spam removed) with `language`, English `text_en` and a `translated` flag |
| [cleaned_comments.csv](outputs/cleaned_comments.csv) | 2 | Each preprocessing stage: `clean_text`, `tokens`, `tokens_no_stop`, `lemmas`, `processed_text` |
| [lexicon_results.csv](outputs/lexicon_results.csv) | 3 | VADER (neg/neu/pos/compound), TextBlob (polarity/subjectivity), AFINN score, each lexicon's label, majority vote |
| [ml_results.txt](outputs/ml_results.txt) | 4 | Accuracy, precision, recall, F1, confusion matrices, and the full comparison tables |
| [confusion_matrix.png](outputs/confusion_matrix.png) | 4 | Confusion matrix of the best model (Logistic Regression) |
| [ml_predictions.csv](outputs/ml_predictions.csv) | 5 | Best model's prediction for every comment |
| [charts/](outputs/charts/) | 3 – 5 | Summary charts (listed in the sections below) |

`offline_translation_cache.json` stores the translations already made, so `task2_translate_comments.py` can re-run in seconds without downloading the model again. It is not committed.

## 2. How to run

**Option A: Google Colab (recommended for the presentation).** Open the notebook, set *Runtime → T4 GPU*, add `YOUTUBE_API_KEY` under Colab *Secrets*, then choose *Run all*. To skip collection, upload `outputs/translated_comments.csv` and `labeled_sample.csv` and start at **Step 11**.

**Option B: local scripts**

```bash
pip install google-api-python-client pandas lingua-language-detector transformers torch sentencepiece \
            vaderSentiment textblob afinn emoji nltk scikit-learn matplotlib
setx YOUTUBE_API_KEY "your key"        # Windows; open a new terminal afterwards
python task1_collect_comments.py        # -> outputs/raw_comments.csv
python task2_translate_comments.py      # -> outputs/translated_comments.csv
python sentiment_analysis.py            # -> everything else in outputs/
```

All random steps use `random_state=42`, so the numbers in this README are reproducible.

---

## 3. Task 1 – Data collection

### Domain and why sentiment analysis matters

In March 2026, the war involving the US, Israel and Iran disrupted oil shipments through the Strait of Hormuz. The Philippines imports about 98% of its oil from the Middle East. It declared a **national energy emergency** with roughly "45 days of fuel left", and fuel prices jumped. Transport groups such as Manibela launched **strikes** (*tigil-pasada*).

Public reaction online was large and emotional. Sentiment analysis shows *how* people feel and *who they blame*. Governments, transport agencies and newsrooms can use this to understand public mood during a crisis faster than surveys can.

### Sources (public news videos only)

| # | Video | Channel | Comments used |
|---|---|---|---|
| 1 | [Anger on streets of Philippines as Iran war energy emergency hits Asian economies](https://www.youtube.com/watch?v=CwsGTa_QZiM) | Sky News | 1,000 |
| 2 | [Philippines has '45 days of fuel left', declaring state of emergency from Iran war](https://www.youtube.com/watch?v=VavXBDH7N0w) | BBC News | 996 |
| 3 | [Philippines has declared a national energy emergency amid fuel crisis](https://www.youtube.com/shorts/WeQSKsZuhmI) | CGTN America | 647 |
| 4 | [How is the Philippines reacting to its energy emergency](https://www.youtube.com/watch?v=ltm23zexfHk) | BBC News | 231 |
| 5 | [Philippines Navigates Fuel Crisis: New Gas Discoveries & Diplomatic Wins Offer Hope](https://www.youtube.com/watch?v=CRU2RoTSFVA) | News Loop | 62 |
| 6 | [Transport groups to strike anew ahead of looming big-time oil price hike](https://www.youtube.com/watch?v=hHIcYvg1PlA) | GMA News | 25 |
| 7 | [New Manibela transport strike set from April 15 to 17 over fuel crisis](https://www.youtube.com/watch?v=akdVN7HTQN8) | ANC 24/7 | 16 |
| 8 | [Commuters struggle amid transport strike and soaring fuel prices](https://www.youtube.com/watch?v=T0gHkSh2ExE) | ABS-CBN News | 6 |
| 9 | [Philippines transport workers launch two-day strike over rising fuel prices](https://www.youtube.com/watch?v=jhKxOzdd_cY) | Al Jazeera English | 4 |
| 10 | [Manibela sets another transport strike from April 15-17 over fuel crisis](https://www.youtube.com/watch?v=PRQ9_Hu-bXk) | ANC 24/7 | 1 |

**Number of comments:** 2,992 collected; **2,988** after removing 4 spam comments. This is well above the 1,000 minimum. The comments were posted between 20 March and 12 November 2026.

### Ethical steps taken

| Protocol rule | What we did |
|---|---|
| 1. Public comments only | Only public videos from news outlets. No private groups or personal pages. |
| 2. No names or identifiers | The collector **never reads** the author name, channel link or profile photo. The comment ID is used in memory to remove duplicates and is **never saved**. `@usernames` inside comment text are masked as `@user`. `raw_comments.csv` contains only `comment_no, video_id, published_at, likes, text`. |
| 3. No engagement | Read-only API key. Nothing was posted, liked or replied to. |
| 4. Sensitive topic (politics) | Replies were not collected (`INCLUDE_REPLIES = False`), because they are mostly personal arguments between users. No names are stored, so no personal story can be traced back to a person. |
| 5. Allowed methods | The **official YouTube Data API v3**, within its free quota (about 30 of 10,000 daily units). No scraping, no login and no bypassing of restrictions. |

**Why YouTube and not Facebook?** Facebook's Graph API does not give students access to comments on pages they do not manage, so collecting there would mean scraping around access limits, which the protocol forbids. YouTube offers an official, documented API for public comments.

## 4. Task 2 – Preprocessing

### Part A: Translation ([task2_translate_comments.py](task2_translate_comments.py), notebook Steps 7 – 10)

All three lexicons are **English-only**. Without translation, *"Bulok na gobyerno, puro magnanakaw"* ("Rotten government, all thieves") would score as neutral, because none of its words are in the lexicon.

| Language | Comments |
|---|---|
| English | 2,754 (92.2%) |
| Tagalog / Taglish | 180 |
| Chinese, Japanese, French, Korean, Spanish, Russian, Italian, Indonesian, Portuguese | 26 |
| No letters (emoji only) | 28 |

* **Language detection:** the `lingua` detector, plus a list of common Tagalog and Cebuano words. Off-the-shelf detectors mislabel short comments and Taglish; for example, "Insane" was detected as Tagalog.
* **Translation:** Meta's **NLLB-200** (`facebook/nllb-200-distilled-600M`), run offline. 206 comments were translated. Long comments are split into sentences first, because the model skips or repeats text on long inputs.
* **Spam removal:** 4 copy-pasted essays of about 7,000 characters each, all from one account.

### Part B: NLP preprocessing ([sentiment_analysis.py](sentiment_analysis.py), notebook Step 12)

| Stage | Example |
|---|---|
| Original (English) | `You're right, you stopped driving. Don't go back to the train to avoid traffic.` |
| 1. Cleaning (lowercase, URLs, punctuation, numbers, `n't`→`not`) | `you re right you stopped driving do not go back to the train to avoid traffic` |
| 2. Tokenization (NLTK `word_tokenize`) | `you · re · right · you · stopped · driving · do · not · go · back · to · the · train · …` |
| 3. Stopword removal (NLTK list, **negations kept**) | `right stopped driving not go back train avoid traffic` |
| 4. Lemmatization (WordNet + POS tags) | `right stop drive not go back train avoid traffic` |

Emojis are turned into words before cleaning, so they survive as features: `😂` → `emoji_face_with_tears_of_joy`.

**Two versions of the text are kept on purpose.** The lexicons receive *lightly* cleaned text (URLs and `@user` removed only), while the ML model receives the fully processed text. The reasons are in [section 8](#8-why-these-choices).

## 5. Task 3 – Lexicon-based sentiment

All three lexicons were applied to every comment. The output is [lexicon_results.csv](outputs/lexicon_results.csv).

| Lexicon | Polarity score | Label rule |
|---|---|---|
| VADER | `compound` from −1 to +1 (plus neg/neu/pos proportions) | ≥ 0.05 positive · ≤ −0.05 negative · otherwise neutral |
| TextBlob | `polarity` from −1 to +1 (plus `subjectivity` from 0 to 1) | > 0 positive · < 0 negative · 0 neutral |
| AFINN | sum of word scores from −5 to +5 | > 0 positive · < 0 negative · 0 neutral |
| Majority vote | the label at least 2 lexicons agree on | neutral if all three disagree |

**Sentiment distribution (all 2,988 comments)**

| | VADER | TextBlob | AFINN | Majority vote |
|---|---|---|---|---|
| Negative | 39.8% | 24.5% | 42.3% | 37.3% |
| Neutral | 24.1% | 43.8% | 30.3% | 33.3% |
| Positive | 36.1% | 31.7% | 27.4% | 29.5% |

The lexicons disagree with each other. VADER and AFINN give the same label on 76% of comments; TextBlob agrees with either one only 55–58% of the time. TextBlob mostly scores adjectives, so comments like *"All Trump's fault"* get 0 (neutral).

**Sample outputs**

| Comment | VADER | TextBlob | AFINN | Manual label |
|---|---|---|---|---|
| Just like America, PH is run by crooks. | **+0.36** positive | 0.00 neutral | +2 positive | negative |
| Why do ya ask ya best friend us for oil? | **+0.81** positive | +1.00 positive | +4 positive | negative (mockery) |
| If America doesn't care about us why should we care about the sanctions… 😅😅 | +0.68 positive | 0.00 neutral | +4 positive | negative |
| OH NO!!!! I'll have to deal with an AI IVR for customer service calls… 😂😂😂 | +0.87 positive | +0.14 positive | −1 negative | negative (sarcasm) |

Charts: [charts/lexicon_score_histograms.png](outputs/charts/lexicon_score_histograms.png), [charts/lexicon_agreement.png](outputs/charts/lexicon_agreement.png) and [charts/sentiment_distribution.png](outputs/charts/sentiment_distribution.png).

## 6. Task 4 – ML-based sentiment

### Ground truth

ML needs correct answers to learn from, and every method needs a reference to be graded against. **500 comments were randomly sampled** (`random_state=42`, emoji-only comments excluded) and labelled by hand in [labeled_sample.csv](labeled_sample.csv). Sarcasm was labelled by its intended meaning.

* **Negative:** 365 (73.0%). Anger, blame, mockery, criticism, fear, sadness.
* **Neutral:** 101 (20.2%). Questions, facts, suggestions without emotion.
* **Positive:** 34 (6.8%). Hope, prayers, praise, gratitude, encouragement.

> ⚠️ **For the group:** the first pass of these labels was drafted with an AI assistant. Please have at least two members review and correct `labeled_sample.csv` before submission, especially the sarcastic and borderline comments. Then re-run `python sentiment_analysis.py`; all numbers and charts update automatically. Inter-annotator agreement between members (for example, Cohen's kappa) would also make a good slide.

### Setup

* **TF-IDF:** unigrams and bigrams, `min_df=2`, `sublinear_tf=True`. This gives about 720 features from the 400 training comments.
* **Logistic Regression:** `class_weight="balanced"`; `C` tuned over {0.3, 1, 3, 10} (best C = 1).
* **Multinomial Naive Bayes:** `alpha` tuned over {0.05, 0.1, 0.3, 1} (best alpha = 0.05).
* **Split:** stratified 80/20, giving 400 train / 100 test. Hyper-parameters are tuned with 5-fold grid search on the **training set only**, scored on macro F1.
* **Robustness check:** 5-fold cross-validation on all 500 labels, so every comment is predicted once by a model that never saw it.

### Results on the held-out test set (n = 100)

| Method | Accuracy | Precision (macro) | Recall (macro) | **F1 (macro)** |
|---|---|---|---|---|
| Majority baseline (always "negative") | 0.730 | 0.243 | 0.333 | 0.281 |
| **Logistic Regression** | 0.660 | 0.458 | 0.465 | **0.460** |
| Multinomial Naive Bayes | **0.760** | 0.492 | 0.432 | 0.440 |
| VADER | 0.480 | 0.433 | 0.457 | 0.395 |
| TextBlob | 0.460 | 0.466 | 0.564 | 0.412 |
| AFINN | 0.540 | 0.454 | 0.540 | 0.445 |
| Lexicon majority vote | 0.490 | 0.438 | 0.529 | 0.418 |

### Results on all 500 labelled comments (ML = 5-fold CV)

| Method | Accuracy | Precision (macro) | Recall (macro) | **F1 (macro)** |
|---|---|---|---|---|
| **Logistic Regression** | 0.700 | 0.494 | 0.476 | **0.482** |
| Multinomial Naive Bayes | 0.730 | 0.411 | 0.374 | 0.365 |
| VADER | 0.490 | 0.462 | 0.559 | 0.427 |
| TextBlob | 0.378 | 0.430 | 0.501 | 0.345 |
| AFINN | 0.512 | 0.461 | 0.563 | 0.438 |
| Lexicon majority vote | 0.474 | 0.451 | 0.559 | 0.417 |

**Confusion matrix of Logistic Regression (test set)**

|  | pred. negative | pred. neutral | pred. positive |
|---|---|---|---|
| **actual negative** (73) | **55** | 11 | 7 |
| **actual neutral** (20) | 8 | **10** | 2 |
| **actual positive** (7) | 6 | 0 | **1** |

![Confusion matrix](outputs/confusion_matrix.png)

All six methods side by side: [charts/confusion_matrices_all_methods.png](outputs/charts/confusion_matrices_all_methods.png). The words the model relies on: [charts/top_words_per_class.png](outputs/charts/top_words_per_class.png).

| Class | Top Logistic Regression features |
|---|---|
| Negative | 😂 face_with_tears_of_joy, america, world, corrupt, trump, not, usa, american, support, stop, suffer, politician |
| Neutral | buy, 🤷 person_shrugging, bicycle, king, oil, reduce, well, let, tax, day |
| Positive | good, president, video, pray, pbbm, god, beauty |

---

## 7. Task 5 – Comparative analysis

### Q1. Which method performed best?

**TF-IDF + Logistic Regression.** It has the highest macro F1 in both evaluations: 0.482 in cross-validation and 0.460 on the test set. It is also the **only method whose predicted distribution matches reality**: 73% / 21% / 6% predicted, against 73% / 20% / 7% manually labelled.

![Sentiment distribution](outputs/charts/sentiment_distribution.png)

Three points are worth explaining in the presentation:

* **Why not Naive Bayes, which has the highest accuracy (0.76)?** Naive Bayes almost always predicts "negative" and **never predicts "positive"** (0 of 7 found). With 73% negative comments, saying "negative" every time already scores 0.73 accuracy, which is why accuracy is misleading here. **Macro F1** weights every class equally, so it exposes this.
* **AFINN is the best lexicon** (macro F1 0.44–0.45), close to the ML models, and it needs no training data. VADER is second. TextBlob is weakest, because it calls many clearly angry comments neutral when they contain no adjectives.
* **The scores are modest overall (F1 below 0.5).** This is a hard dataset: sarcastic, political, partly machine-translated, and with only 34 positive examples. Positive is the weakest class for every method.

### Q2. Why did the lexicons differ from ML?

1. **Lexicons count words; people express meaning.** About a third of the negative comments (**125 of 365**) were scored *positive* by VADER. Most are **sarcasm** (*"Thank you US and Israel"*, *"Trump will fix everything 🎉"*) or use positive words inside negative sentences (*"Just like America, PH is run by crooks"*; "like" is a positive word for VADER).
2. **Domain vocabulary.** General lexicons do not know that *puppet*, *lapdog*, *vassal*, *crooks* and *colonial master* are insults in this debate, and they treat *help*, *friend*, *care* and *ally* as positive even in *"Why doesn't your best friend the US help?"*.
3. **Emoji meaning changes with context.** VADER reads 😂 and 🤣 as joy. In this domain they signal **mockery**: 😂 is the strongest *negative* feature the Logistic Regression model learned.
4. **ML learns from this domain's labels; lexicons are fixed, general-purpose dictionaries.** That is ML's advantage, and also its cost. It depends on human-labelled data, and with only 500 labels (34 positive) it still misses most positive comments.
5. **Different failure styles.** Lexicons over-predict *positive* (27–36% vs. 7% real), while the ML models lean towards the majority class. The lexicon majority vote does not fix this, because the three lexicons share the same blind spots.

### Q3. What is the emotional distribution of this domain?

**Overwhelmingly negative: about 73% negative, 20% neutral, 7% positive.** This is consistent across the manual labels and the best model's predictions on all 2,988 comments. The four biggest videos (Sky, BBC ×2, CGTN) are all 71–76% negative and only 5–7% positive. The exception is the News Loop video titled *"…Diplomatic Wins **Offer Hope**"*: it is 50% negative and **21% positive**. The emotional framing of a news story seems to shape the emotion of its audience (see [charts/sentiment_by_video.png](outputs/charts/sentiment_by_video.png)).

The negativity is mainly **anger and blame**, not sadness. Two targets dominate:

* **External:** the US, Israel and Trump for starting the war (*"All Trump's fault"*, *"Philippines is a puppet to the West, that's karma"*). Many of these comments come from foreign viewers of BBC and Sky News.
* **Internal:** Philippine leaders, for corruption and lack of planning (*"Corrupt leaders + greed oligarchs = poor country 😢"*, the "flood control" corruption scandal, the impeachment focus).

Neutral comments are mostly **practical suggestions**: solar, EVs, bicycles, buying Russian or Indonesian oil. Positive comments are rare and mostly **prayers, hope and support for the president** (*"Praying for all in the Philippines"*, *"Hopefully this will push that nation to be more self-sustaining 💪"*).

### Q4. How does this relate to affective computing?

See [section 10](#10-conclusion-and-relation-to-affective-computing).

---

## 8. Why these choices?

| Choice | Reason |
|---|---|
| **YouTube Data API** | Official, legal access to public comments with no scraping, as the ethical protocol requires. Facebook does not give students comment access. |
| **Translate to English (NLLB-200, offline)** | The lexicons only understand English. NLLB supports Tagalog and Cebuano, runs free with no rate limits, and needs no account. Google Translate blocked us after about 100 requests (HTTP 429). |
| **Two versions of the text** | VADER is designed for social media and *uses* CAPS, `!!!`, emojis and punctuation as intensity cues, so stripping them would hurt it. ML needs normalised tokens so that "Corrupt!!", "corrupt" and "corruption" count as related features. |
| **Keep negations in stopword removal** | The standard NLTK list removes *not*, *no* and *never*, which would turn "not good" into "good". |
| **POS-aware lemmatization (not stemming)** | Lemmas are real words (*driving → drive*, *prices → price*), which keeps features readable for interpretation. Stemming produces non-words (Porter: *crisis → crisi*, *emergency → emerg*). |
| **Emojis converted to words** | Emojis carry much of the emotion in comments. Deleting them would throw away the model's single strongest feature (😂 = mockery). |
| **TF-IDF with bigrams** | Down-weights words found everywhere (*philippines*, *oil*) and captures short phrases such as *"not send"* and *"best friend"*. |
| **Logistic Regression** | A strong linear baseline for text. Its weights are **interpretable**, so we can show *why* it decides. `class_weight="balanced"` counters the 73% negative imbalance. |
| **Multinomial Naive Bayes** | The classic text-classification baseline from the brief. Fast, and works with small data. Included for comparison. |
| **Manual gold labels** | The lexicons cannot be graded without ground truth. Training ML on lexicon output would only teach it to copy the lexicons' mistakes. |
| **Stratified split + CV + grid search on train only** | Keeps the class balance in both sets and prevents test leakage. CV on all 500 confirms that the 100-comment test result is not luck. |
| **Macro F1 as the main metric** | The data is imbalanced. Accuracy rewards always saying "negative" (0.73); macro F1 treats each class equally. |
| **VADER ±0.05 threshold** | The cut-off recommended by VADER's authors. TextBlob and AFINN use 0, because a score of exactly 0 means no sentiment words were found. |

## 9. Challenges and limitations

* **Sarcasm and irony** was the main source of error for the lexicons, and still hard for ML.
* **Code-switching (Taglish) and slang.** Translation sometimes loses meaning (*"humihithit pa nang shabu"*, "still smoking meth", became *"still coughing"*). This adds noise for every method.
* **Class imbalance.** Only 34 positive examples, so every method is weak on that class.
* **Small labelled set.** 500 labels, 100 of them for testing, so a single comment changes test F1 by about 0.01. Cross-validation was added to compensate.
* **Single annotator.** The labels reflect one reading; sarcasm in particular is subjective. Multiple annotators and an agreement score would make the ground truth stronger.
* **Sampling bias.** Two international videos (Sky News and BBC) supply 67% of the comments, so many commenters are foreign. The dataset represents *YouTube audiences of international news*, not Filipinos in general.
* **Three-class valence only.** Anger and fear are both "negative" here, although they mean very different things for a crisis response.

## 10. Conclusion and relation to affective computing

**Conclusion.** Public reaction to the 2026 fuel crisis on YouTube is overwhelmingly negative (about 73%), driven by **anger and blame** towards foreign powers and domestic leadership, and expressed largely through **sarcasm and mocking emojis**. A domain-trained **TF-IDF + Logistic Regression** model captured this best. General-purpose lexicons misread a third of the angry comments as positive, because they score words rather than intent.

**Relation to affective computing.** Affective computing (Picard, 1997) is the study of systems that **recognise, interpret and respond to human emotion**. This project is a text-based example of the *recognition* step, and it shows several of the field's central lessons:

1. **Emotion is often expressed indirectly.** People rarely write "I am angry"; they write *"Thank you USA 🙂"*. A machine needs context and pragmatics, not only a dictionary of emotion words.
2. **Affect is context- and culture-dependent.** 😂 means joy in one community and contempt in another. Taglish and Filipino slang need local resources. This argues for **domain-adapted, data-driven** models over universal lexicons.
3. **Machines learn emotion from human judgement.** The ML model only became better than the lexicons because humans labelled examples. The quality of affective systems depends on the quality and diversity of those human annotations.
4. **Valence is only one dimension.** Real affective systems also model *arousal* and *discrete emotions* (anger, fear, sadness, joy). Separating anger (protests, blame) from fear (fuel running out) would be more useful to decision-makers.
5. **Ethics is part of the design.** Emotion data is personal. Anonymisation, public sources and no interaction, as followed here, are what make affect monitoring acceptable.

**Practical value.** An affect-aware system could monitor public sentiment during crises like this, flag sudden surges of anger (for example, before strikes), and show which issues drive them (corruption vs. foreign policy). Agencies could then communicate and respond earlier.

## 11. Task 6 – Presentation outline

The notebook contains **🎤 Presentation notes** under each step. Suggested mapping:

| Slide | Content | Source |
|---|---|---|
| 1. Title page | Members, course, instructor, section, topic | table at the top of this README |
| 2. Introduction | Domain, and why sentiment analysis matters | [§3](#3-task-1--data-collection) |
| 3. Dataset & collection | 10 source links, ethical steps, 2,992 → 2,988 comments | [§3](#3-task-1--data-collection), notebook Steps 3 – 6 |
| 4. Preprocessing | Translation table, 5-stage example table | [§4](#4-task-2--preprocessing), notebook Step 12 (screenshot) |
| 5. Lexicon analysis | Sample outputs table, distribution chart | [§5](#5-task-3--lexicon-based-sentiment), `charts/sentiment_distribution.png` |
| 6. ML analysis | TF-IDF setup, results table, confusion matrix, top words | [§6](#6-task-4--ml-based-sentiment), `confusion_matrix.png`, `charts/top_words_per_class.png` |
| 7. Comparison & discussion | Best model, emotional patterns, challenges | [§7](#7-task-5--comparative-analysis), [§9](#9-challenges-and-limitations) |
| 8. Conclusion & affective computing | | [§10](#10-conclusion-and-relation-to-affective-computing) |
| 9. References | | [§12](#12-references) |

## 12. References

* Hutto, C. J., & Gilbert, E. (2014). VADER: A parsimonious rule-based model for sentiment analysis of social media text. *Proceedings of the International AAAI Conference on Web and Social Media, 8*(1), 216–225.
* Nielsen, F. Å. (2011). A new ANEW: Evaluation of a word list for sentiment analysis in microblogs. *Proceedings of the ESWC2011 Workshop on Making Sense of Microposts*, 93–98.
* Loria, S. (2018). *TextBlob: Simplified text processing* (documentation). https://textblob.readthedocs.io/
* Picard, R. W. (1997). *Affective computing*. MIT Press.
* NLLB Team, Costa-jussà, M. R., et al. (2022). No language left behind: Scaling human-centered machine translation. *arXiv:2207.04672*.
* Pedregosa, F., et al. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research, 12*, 2825–2830.
* Bird, S., Klein, E., & Loper, E. (2009). *Natural language processing with Python*. O'Reilly Media.
* Liu, B. (2012). *Sentiment analysis and opinion mining*. Morgan & Claypool.
* Google. *YouTube Data API v3 documentation*. https://developers.google.com/youtube/v3
* Source videos: see the table in [§3](#3-task-1--data-collection).
