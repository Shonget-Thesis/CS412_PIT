**Department of Computer Science**
**College of Information Technology and Computing**
**CS 413 – CS Elective 2 (Affective Computing)**

# Laboratory Manual Submission Form

| | |
|---|---|
| **Sem and SY** | 1st Sem, S.Y. 2025–2026 |
| **Topic** | Sentiment Analysis of Public Reactions to the 2026 Philippine Fuel Crisis |
| **Week No(s)** | Week 14 – Task 6: Final Presentation |
| **Date** | _fill in_ |
| **Name** | _fill in_ |
| **Course & Section** | _fill in_ |
| **Score** | |

---

## Answer Starts here:

## 1. Title Page

**Project title:** Sentiment Analysis of Public Reactions to the 2026 Philippine Fuel Crisis

| | |
|---|---|
| **Group members** | _Member 1_, _Member 2_, _Member 3_, _Member 4_ |
| **Course** | CS 413 – CS Elective 2 (Affective Computing) |
| **Instructor** | _fill in_ |
| **Section** | _fill in_ |
| **Topic selected** | Public sentiment on the Philippine fuel crisis, the national energy emergency and transport strikes, as expressed in YouTube comments |

---

## 2. Introduction

### 2.1 The domain

In March 2026, the war involving the United States, Israel and Iran disrupted oil shipments passing through the Strait of Hormuz. The Philippines imports about 98% of its oil from the Middle East, so the effect on the country was immediate. The government declared a **national energy emergency**, with reports that the country had roughly "45 days of fuel left", and fuel prices rose sharply. In response, transport groups such as Manibela organised a series of transport strikes (*tigil-pasada*), which disrupted the daily commute of many Filipinos.

These events produced a large volume of public reaction online, much of it on the comment sections of news videos. The comments range from anger at the government and at foreign powers, to fear about rising prices, to practical suggestions and expressions of hope.

### 2.2 Why sentiment analysis matters in this domain

Sentiment analysis is the automatic identification of the emotional polarity (negative, neutral or positive) of a piece of text. In a crisis like this, it is valuable for several reasons:

1. **Speed.** Surveys take weeks to design, run and analyse. Sentiment analysis of public comments can show the public mood within hours of an announcement.
2. **Scale.** Thousands of comments cannot be read manually in a useful amount of time, but they can be classified automatically.
3. **Understanding blame and concern.** Beyond whether people are negative, the analysis shows *what* drives the emotion (for example, corruption versus foreign policy), which helps agencies decide how to communicate.
4. **Early warning.** A sudden rise in anger can signal coming protests or strikes, allowing government, transport agencies and newsrooms to respond earlier.

The goal of this project is to measure the sentiment of public YouTube comments about the fuel crisis using two families of methods, **lexicon-based** (VADER, TextBlob, AFINN) and **machine-learning-based** (TF-IDF with Logistic Regression and Naive Bayes), and to compare which approach captures the emotions of this domain best.

---

## 3. Dataset & Collection Process

### 3.1 Source links

Comments were collected only from **public videos posted by news outlets**, using the official **YouTube Data API v3**.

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

The collection script (`task1_collect_comments.py`) requests the top-level comments of each video through the API's `commentThreads` endpoint, removes duplicates, and saves the results to `outputs/raw_comments.csv`. The whole collection used only about 30 of the 10,000 free daily API quota units.

**Why YouTube and not Facebook?** Facebook's Graph API does not give students access to comments on pages they do not manage. Collecting from Facebook would have required scraping around access limits, which the ethical protocol forbids. YouTube provides an official, documented API for public comments.

### 3.2 Ethical steps taken

| Protocol rule | What we did |
|---|---|
| 1. Use public comments only | Only public videos from established news outlets were used. No private groups, closed communities or personal pages were accessed. |
| 2. Do not collect names or identifiers | The collector **never reads** the author's name, channel link or profile photo. The comment ID is used only in memory to remove duplicates and is **never saved**. Any `@username` mentioned inside a comment's text is masked as `@user`. The saved file contains only `comment_no, video_id, published_at, likes, text`. |
| 3. Do not engage with users | A read-only API key was used. Nothing was posted, liked or replied to. |
| 4. Handle sensitive topics carefully | The topic is political. Replies to comments were not collected, since they are mostly personal arguments between users. Because no names are stored, no comment can be traced back to a person. |
| 5. Use only allowed methods | The official YouTube Data API v3 was used within its free quota. There was no scraping, no login and no bypassing of restrictions. |

### 3.3 Number of comments

| Stage | Count |
|---|---|
| Comments collected | **2,992** |
| Spam removed (4 copy-pasted essays of about 7,000 characters each, from one account) | −4 |
| **Final dataset** | **2,988** |
| Manually labelled sample (ground truth for evaluation and ML training) | **500** |

The comments were posted between 20 March and 12 November 2026. The dataset is well above the required minimum of 1,000 comments.

---

## 4. Preprocessing Techniques

Preprocessing was done in two parts: translation of non-English comments, followed by standard NLP preprocessing.

### 4.1 Part A – Language detection and translation

All three lexicons used in this project (VADER, TextBlob, AFINN) are **English-only**. A Tagalog comment such as *"Bulok na gobyerno, puro magnanakaw"* ("Rotten government, all thieves") would be scored as neutral, because none of its words are in the English lexicons. Non-English comments therefore had to be translated first.

| Language | Comments |
|---|---|
| English | 2,754 (92.2%) |
| Tagalog / Taglish | 180 |
| Chinese, Japanese, French, Korean, Spanish, Russian, Italian, Indonesian, Portuguese | 26 |
| No letters (emoji only) | 28 |

- **Language detection:** the `lingua` language detector, combined with a list of common Tagalog and Cebuano words. Off-the-shelf detectors often mislabel short comments and Taglish; for example, the English word "Insane" was detected as Tagalog.
- **Translation:** Meta's **NLLB-200** model (`facebook/nllb-200-distilled-600M`), run offline. It supports Tagalog and Cebuano and has no rate limits (Google Translate blocked our requests after about 100 calls). **206 comments** were translated. Long comments were split into sentences first, because the model tends to skip or repeat text on long inputs.

### 4.2 Part B – NLP preprocessing

The following stages were applied to every comment (script `sentiment_analysis.py`, notebook Step 12):

1. **Cleaning:** convert to lowercase; remove URLs, `@user` mentions, punctuation and numbers; expand contractions such as `n't` → `not`.
2. **Emoji handling:** emojis are converted to words before cleaning so that they survive as features, e.g. 😂 → `emoji_face_with_tears_of_joy`.
3. **Tokenization:** NLTK `word_tokenize`.
4. **Stopword removal:** NLTK English stopword list, **with negation words (*not*, *no*, *never*) kept**, because removing them would turn "not good" into "good".
5. **Lemmatization:** WordNet lemmatizer with part-of-speech tags, so words are reduced to real dictionary forms (*driving* → *drive*, *prices* → *price*).

**Example of each stage:**

| Stage | Output |
|---|---|
| Original (English) | `You're right, you stopped driving. Don't go back to the train to avoid traffic.` |
| 1. Cleaning | `you re right you stopped driving do not go back to the train to avoid traffic` |
| 2. Tokenization | `you · re · right · you · stopped · driving · do · not · go · back · to · the · train · …` |
| 3. Stopword removal (negations kept) | `right stopped driving not go back train avoid traffic` |
| 4. Lemmatization (POS-aware) | `right stop drive not go back train avoid traffic` |

**Two versions of the text were kept on purpose.**

- The **lexicons** receive *lightly* cleaned text (only URLs and `@user` removed). VADER is designed for social media and uses capital letters, repeated punctuation (`!!!`) and emojis as intensity cues, so stripping them would reduce its accuracy.
- The **ML models** receive the fully processed text, so that variants such as "Corrupt!!", "corrupt" and "corruption" are treated as related features.

Lemmatization was chosen over stemming because stemming produces non-words (the Porter stemmer turns *crisis* into *crisi* and *emergency* into *emerg*), which makes the learned features harder to interpret.

All intermediate stages are saved in `outputs/cleaned_comments.csv` (`clean_text`, `tokens`, `tokens_no_stop`, `lemmas`, `processed_text`).

---

## 5. Lexicon Analysis (VADER / TextBlob / AFINN)

### 5.1 Method

All three lexicons were applied to all 2,988 comments. The results are saved in `outputs/lexicon_results.csv`.

| Lexicon | Polarity score | Label rule |
|---|---|---|
| VADER | `compound` score from −1 to +1 (plus negative/neutral/positive proportions) | ≥ 0.05 positive, ≤ −0.05 negative, otherwise neutral |
| TextBlob | `polarity` from −1 to +1 (plus `subjectivity` from 0 to 1) | > 0 positive, < 0 negative, 0 neutral |
| AFINN | sum of word scores, each word rated −5 to +5 | > 0 positive, < 0 negative, 0 neutral |
| Majority vote | the label that at least two lexicons agree on | neutral if all three disagree |

The VADER threshold of ±0.05 is the cut-off recommended by its authors. TextBlob and AFINN use 0, because a score of exactly 0 means no sentiment words were found.

### 5.2 Sample outputs

| Comment | VADER | TextBlob | AFINN | Manual label |
|---|---|---|---|---|
| Just like America, PH is run by crooks. | +0.36 positive | 0.00 neutral | +2 positive | negative |
| Why do ya ask ya best friend us for oil? | +0.81 positive | +1.00 positive | +4 positive | negative (mockery) |
| If America doesn't care about us why should we care about the sanctions… 😅😅 | +0.68 positive | 0.00 neutral | +4 positive | negative |
| OH NO!!!! I'll have to deal with an AI IVR for customer service calls… 😂😂😂 | +0.87 positive | +0.14 positive | −1 negative | negative (sarcasm) |

These examples show the main weakness of lexicons in this domain. Each of these comments is negative in meaning, but contains words that the lexicons consider positive (*like*, *best friend*, *care*) or emojis that VADER reads as joy (😂, 😅).

### 5.3 Sentiment distribution

| | VADER | TextBlob | AFINN | Majority vote |
|---|---|---|---|---|
| Negative | 39.8% | 24.5% | 42.3% | 37.3% |
| Neutral | 24.1% | 43.8% | 30.3% | 33.3% |
| Positive | 36.1% | 31.7% | 27.4% | 29.5% |

![Sentiment distribution chart](outputs/charts/sentiment_distribution.png)

**Observations:**

- The lexicons disagree with each other considerably. VADER and AFINN give the same label to 76% of comments, but TextBlob agrees with either of them only 55–58% of the time (see `outputs/charts/lexicon_agreement.png`).
- TextBlob labels the most comments neutral (43.8%). It mainly scores adjectives, so a clearly angry comment such as *"All Trump's fault"* receives a score of 0.
- All three lexicons predict far more positive comments (27–36%) than the manual labels show (about 7%).

---

## 6. ML-Based Analysis

### 6.1 Ground truth

Machine learning needs correct answers to learn from, and every method needs a reference to be graded against. **500 comments were randomly sampled** (`random_state=42`, emoji-only comments excluded) and labelled by hand in `labeled_sample.csv`. Sarcastic comments were labelled by their intended meaning.

| Label | Count | Description |
|---|---|---|
| Negative | 365 (73.0%) | Anger, blame, mockery, criticism, fear, sadness |
| Neutral | 101 (20.2%) | Questions, facts, suggestions without emotion |
| Positive | 34 (6.8%) | Hope, prayers, praise, gratitude, encouragement |

### 6.2 TF-IDF feature extraction

The processed text was converted into numerical features using **TF-IDF** (Term Frequency – Inverse Document Frequency), which gives higher weight to words that are frequent in a comment but rare across the dataset, and down-weights words that appear everywhere (such as *philippines* and *oil*).

- Unigrams and bigrams (`ngram_range=(1, 2)`), so short phrases such as *"not send"* and *"best friend"* are captured
- `min_df=2` (a term must appear in at least two comments)
- `sublinear_tf=True`
- Result: **720 features** from the 400 training comments

### 6.3 Models and training setup

- **Logistic Regression** with `class_weight="balanced"` to counter the 73% negative class imbalance. `C` was tuned over {0.3, 1, 3, 10}; best `C = 1`.
- **Multinomial Naive Bayes**, the classic text-classification baseline. `alpha` was tuned over {0.05, 0.1, 0.3, 1}; best `alpha = 0.05`.
- **Data split:** stratified 80/20, giving 400 training and 100 test comments with the same class balance.
- **Hyper-parameter tuning:** 5-fold grid search on the **training set only**, scored on macro F1, to avoid leaking test data.
- **Robustness check:** 5-fold cross-validation on all 500 labelled comments, so every comment is predicted once by a model that never saw it.

### 6.4 Results on the held-out test set (n = 100)

| Method | Accuracy | Precision (macro) | Recall (macro) | F1 (macro) |
|---|---|---|---|---|
| Majority baseline (always "negative") | 0.730 | 0.243 | 0.333 | 0.281 |
| **Logistic Regression** | 0.660 | 0.458 | 0.465 | **0.460** |
| Multinomial Naive Bayes | **0.760** | 0.492 | 0.432 | 0.440 |

**Per-class results – Logistic Regression**

| Class | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| Negative | 0.797 | 0.753 | 0.775 | 73 |
| Neutral | 0.476 | 0.500 | 0.488 | 20 |
| Positive | 0.100 | 0.143 | 0.118 | 7 |

**Per-class results – Multinomial Naive Bayes**

| Class | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| Negative | 0.775 | 0.945 | 0.852 | 73 |
| Neutral | 0.700 | 0.350 | 0.467 | 20 |
| Positive | 0.000 | 0.000 | 0.000 | 7 |

**Cross-validated results on all 500 labelled comments**

| Method | Accuracy | Precision (macro) | Recall (macro) | F1 (macro) |
|---|---|---|---|---|
| **Logistic Regression** | 0.700 | 0.494 | 0.476 | **0.482** |
| Multinomial Naive Bayes | 0.730 | 0.411 | 0.374 | 0.365 |

### 6.5 Confusion matrices (test set)

**Logistic Regression**

| | Predicted negative | Predicted neutral | Predicted positive |
|---|---|---|---|
| **Actual negative** (73) | **55** | 11 | 7 |
| **Actual neutral** (20) | 8 | **10** | 2 |
| **Actual positive** (7) | 6 | 0 | **1** |

![Confusion matrix – Logistic Regression](outputs/confusion_matrix.png)

**Multinomial Naive Bayes**

| | Predicted negative | Predicted neutral | Predicted positive |
|---|---|---|---|
| **Actual negative** (73) | **69** | 3 | 1 |
| **Actual neutral** (20) | 13 | **7** | 0 |
| **Actual positive** (7) | 7 | 0 | **0** |

Naive Bayes predicts "negative" for almost every comment and never correctly identifies a positive one. Logistic Regression spreads its predictions more evenly across the three classes.

### 6.6 Most influential words

The Logistic Regression coefficients show which features the model relies on for each class:

| Class | Top features |
|---|---|
| Negative | 😂 face_with_tears_of_joy, america, world, corrupt, trump, not, usa, american, support, stop, suffer, politician |
| Neutral | buy, 🤷 person_shrugging, bicycle, king, oil, reduce, well, let, tax, day |
| Positive | good, president, video, pray, pbbm, god, beauty |

![Top words per class](outputs/charts/top_words_per_class.png)

---

## 7. Comparison & Discussion

### 7.1 Which model is best?

**Comparison of all methods on the same test set (n = 100):**

| Method | Accuracy | Precision (macro) | Recall (macro) | F1 (macro) |
|---|---|---|---|---|
| Majority baseline | 0.730 | 0.243 | 0.333 | 0.281 |
| **Logistic Regression** | 0.660 | 0.458 | 0.465 | **0.460** |
| Multinomial Naive Bayes | 0.760 | 0.492 | 0.432 | 0.440 |
| VADER | 0.480 | 0.433 | 0.457 | 0.395 |
| TextBlob | 0.460 | 0.466 | 0.564 | 0.412 |
| AFINN | 0.540 | 0.454 | 0.540 | 0.445 |
| Lexicon majority vote | 0.490 | 0.438 | 0.529 | 0.418 |

![Confusion matrices of all methods](outputs/charts/confusion_matrices_all_methods.png)

**The best model is TF-IDF + Logistic Regression.** It has the highest macro F1 in both evaluations (0.460 on the test set and 0.482 in cross-validation). It is also the only method whose predicted distribution matches the real one: it predicts 73% negative, 21% neutral and 6% positive, against 73%, 20% and 7% in the manual labels.

**Why macro F1 and not accuracy?** The data is imbalanced: 73% of comments are negative. A model that always answers "negative" already reaches 0.73 accuracy while being useless. Naive Bayes has the highest accuracy (0.76) for exactly this reason: it almost always predicts negative and never finds a positive comment. Macro F1 weights each class equally, so it exposes this behaviour.

**Among the lexicons, AFINN performed best** (macro F1 0.445), close to the ML models, with the advantage of needing no training data. VADER was second, and TextBlob was weakest because it labels many angry comments without adjectives as neutral.

Overall scores are modest (F1 below 0.5) because the dataset is difficult: it is sarcastic, political, partly machine-translated, and has only 34 positive examples. Positive is the weakest class for every method.

### 7.2 Why did the lexicons differ from ML?

1. **Lexicons count words; people express meaning.** About a third of the negative comments (125 of 365) were scored positive by VADER. Most are sarcasm (*"Thank you US and Israel"*, *"Trump will fix everything 🎉"*) or contain positive words inside negative sentences (*"Just like America, PH is run by crooks"*, where *like* counts as positive).
2. **Domain vocabulary.** General-purpose lexicons do not know that *puppet*, *lapdog*, *vassal*, *crooks* and *colonial master* are insults in this debate, and they treat *help*, *friend*, *care* and *ally* as positive even in mocking questions.
3. **Emoji meaning depends on context.** VADER reads 😂 and 🤣 as joy, but in this domain they signal mockery. 😂 is the strongest negative feature learned by Logistic Regression.
4. **ML learns from domain labels.** The ML models learn from human-labelled examples of this specific domain, while lexicons are fixed, general dictionaries. The cost is that ML depends on labelled data, and with only 500 labels it still misses most positive comments.
5. **Different failure styles.** Lexicons over-predict positive (27–36% versus 7% real), while ML models lean towards the majority class. The lexicon majority vote does not fix this, because all three lexicons share the same blind spots.

### 7.3 Emotional patterns in the domain

**The public reaction is overwhelmingly negative: about 73% negative, 20% neutral and 7% positive.** This is consistent between the manual labels and the best model's predictions on all 2,988 comments.

![Sentiment by video](outputs/charts/sentiment_by_video.png)

- **The negativity is mainly anger and blame**, not sadness. Two targets dominate:
  - **External blame:** the United States, Israel and Trump, for starting the war (*"All Trump's fault"*, *"Philippines is a puppet to the West, that's karma"*). Many of these comments come from foreign viewers of BBC and Sky News.
  - **Internal blame:** Philippine leaders, for corruption and lack of planning (*"Corrupt leaders + greed oligarchs = poor country 😢"*, references to the flood control corruption scandal and the focus on impeachment).
- **Neutral comments** are mostly practical suggestions: solar power, electric vehicles, bicycles, and buying oil from Russia or Indonesia.
- **Positive comments** are rare and mostly prayers, hope and support for the president (*"Praying for all in the Philippines"*, *"Hopefully this will push that nation to be more self-sustaining 💪"*).
- **News framing affects audience emotion.** The four largest videos (Sky News, BBC ×2, CGTN) are all 71–76% negative and only 5–7% positive. The exception is the News Loop video titled *"…Diplomatic Wins Offer Hope"*, which is 50% negative and 21% positive.

### 7.4 Challenges

- **Sarcasm and irony** were the main source of errors for the lexicons and remain difficult for ML.
- **Code-switching (Taglish) and slang.** Translation sometimes loses meaning; for example, *"humihithit pa nang shabu"* ("still smoking meth") was translated as *"still coughing"*. This adds noise for every method.
- **Class imbalance.** With only 34 positive examples, every method is weak on the positive class.
- **Small labelled set.** With 100 test comments, a single comment changes the test F1 by about 0.01. Cross-validation on all 500 labels was added to compensate.
- **Single annotator.** The labels reflect one reading, and sarcasm is subjective. Multiple annotators with an agreement measure (such as Cohen's kappa) would strengthen the ground truth.
- **Sampling bias.** Two international videos (Sky News and BBC) supply 67% of the comments, so many commenters are foreign. The dataset represents YouTube audiences of international news, not Filipinos in general.
- **Three-class valence only.** Anger and fear are both labelled "negative", although they mean very different things for a crisis response.

---

## 8. Conclusion and Relation to Affective Computing

### 8.1 Conclusion

Public reaction to the 2026 Philippine fuel crisis on YouTube is overwhelmingly negative (about 73%), driven mainly by **anger and blame** directed at foreign powers and at domestic leadership, and frequently expressed through **sarcasm and mocking emojis**.

A domain-trained **TF-IDF + Logistic Regression** model captured these emotions best, achieving the highest macro F1 (0.460 on the test set, 0.482 in cross-validation) and the most realistic sentiment distribution. General-purpose lexicons misread about a third of the angry comments as positive, because they score individual words rather than the intent of the comment. Among the lexicons, AFINN performed best and remains a useful option when no labelled data is available.

### 8.2 Relation to affective computing

Affective computing (Picard, 1997) is the study of systems that **recognise, interpret and respond to human emotion**. This project is a text-based example of the *recognition* step, and it illustrates several central lessons of the field:

1. **Emotion is often expressed indirectly.** People rarely write "I am angry"; they write *"Thank you USA 🙂"*. A machine needs context and pragmatics, not only a dictionary of emotion words.
2. **Affect depends on context and culture.** 😂 means joy in one community and contempt in another. Taglish and Filipino slang require local resources. This supports the use of domain-adapted, data-driven models over universal lexicons.
3. **Machines learn emotion from human judgement.** The ML model outperformed the lexicons only because humans labelled examples. The quality of an affective system depends on the quality and diversity of its human annotations.
4. **Valence is only one dimension of emotion.** Full affective systems also model arousal and discrete emotions such as anger, fear, sadness and joy. Distinguishing anger (protests, blame) from fear (fuel running out) would be more useful to decision-makers.
5. **Ethics is part of the design.** Emotional data is personal. Anonymisation, use of public sources and no interaction with users, as followed in this project, are what make affect monitoring acceptable.

**Practical value.** An affect-aware system built on this approach could monitor public sentiment during crises, flag sudden surges of anger (for example, before transport strikes), and show which issues drive them, allowing government agencies to communicate and respond earlier.

---

## 9. References

- Bird, S., Klein, E., & Loper, E. (2009). *Natural language processing with Python*. O'Reilly Media.
- Google. (n.d.). *YouTube Data API v3 documentation*. https://developers.google.com/youtube/v3
- Hutto, C. J., & Gilbert, E. (2014). VADER: A parsimonious rule-based model for sentiment analysis of social media text. *Proceedings of the International AAAI Conference on Web and Social Media, 8*(1), 216–225.
- Liu, B. (2012). *Sentiment analysis and opinion mining*. Morgan & Claypool.
- Loria, S. (2018). *TextBlob: Simplified text processing*. https://textblob.readthedocs.io/
- Nielsen, F. Å. (2011). A new ANEW: Evaluation of a word list for sentiment analysis in microblogs. *Proceedings of the ESWC2011 Workshop on Making Sense of Microposts*, 93–98.
- NLLB Team, Costa-jussà, M. R., et al. (2022). No language left behind: Scaling human-centered machine translation. *arXiv:2207.04672*.
- Pedregosa, F., et al. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research, 12*, 2825–2830.
- Picard, R. W. (1997). *Affective computing*. MIT Press.
- Source videos: see the table in Section 3.1.
