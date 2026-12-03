# Task 6: Final Presentation

## Sentiment Analysis of Public Reactions to the 2026 Philippine Fuel Crisis

---

## Slide 1 – Title Page

# Sentiment Analysis of Public Reactions to the 2026 Philippine Fuel Crisis
### YouTube comments on the national energy emergency and transport strikes

| | |
|---|---|
| **Group members** | _Member 1_ · _Member 2_ · _Member 3_ · _Member 4_ |
| **Course** | CS 413 – CS Elective 2 (Affective Computing) |
| **Instructor** | _Instructor name_ |
| **Section** | _Section_ |
| **Semester** | 1st Semester, S.Y. 2025–2026 |
| **Topic selected** | Public sentiment on the Philippine fuel crisis, the national energy emergency and transport strikes |

---

## Slide 2 – Introduction

### The domain
- **March 2026:** the war involving the US, Israel and Iran disrupted oil shipments through the **Strait of Hormuz**.
- The Philippines imports **about 98% of its oil** from the Middle East.
- The government declared a **national energy emergency** with roughly **"45 days of fuel left"**. Fuel prices jumped.
- Transport groups such as **Manibela** launched strikes (*tigil-pasada*).

### Why sentiment analysis matters
- Public reaction online was **large and emotional**.
- Sentiment analysis shows **how people feel** and **who they blame**.
- Governments, transport agencies and newsrooms can read public mood **faster than surveys can**, and respond earlier (for example, before strikes escalate).

---

## Slide 3 – Dataset & Collection Process

### Source links (public news videos only, via the YouTube Data API v3)

| # | Video | Channel | Comments |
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

### Ethical steps taken

| Rule | What we did |
|---|---|
| Public comments only | Public news-outlet videos only. No private groups or personal pages. |
| No names or identifiers | Author names, channel links and profile photos were **never read**. Comment IDs were used in memory only to remove duplicates, then discarded. `@usernames` in text were masked as `@user`. |
| No engagement | Read-only API key. Nothing was posted, liked or replied to. |
| Sensitive topic (politics) | Replies were not collected, since they are mostly personal arguments between users. |
| Allowed methods | Official **YouTube Data API v3**, within the free quota. No scraping, no login, no bypassing restrictions. |

> **Why not Facebook?** Its Graph API gives students no access to comments on pages they don't manage, so collecting there would mean scraping, which the protocol forbids.

### Number of comments
- **2,992** comments collected (posted 20 March – 12 November 2026)
- **2,988** after removing 4 spam comments
- **500** randomly sampled and **labelled by hand** as ground truth

---

## Slide 4 – Preprocessing Techniques

### Part A – Translation
All three lexicons are **English-only**. Without translation, *"Bulok na gobyerno, puro magnanakaw"* ("Rotten government, all thieves") would score as neutral.

| Language | Comments |
|---|---|
| English | 2,754 (92.2%) |
| Tagalog / Taglish | 180 |
| 9 other languages (Chinese, Japanese, French, Korean, …) | 26 |
| Emoji only | 28 |

- **Language detection:** `lingua` plus a list of common Tagalog/Cebuano words
- **Translation:** Meta's **NLLB-200** (offline) → 206 comments translated

### Part B – NLP pipeline (example)

| Stage | Output |
|---|---|
| Original | `You're right, you stopped driving. Don't go back to the train to avoid traffic.` |
| 1. Cleaning | `you re right you stopped driving do not go back to the train to avoid traffic` |
| 2. Tokenization | `you · re · right · you · stopped · driving · do · not · go · back · …` |
| 3. Stopword removal (**negations kept**) | `right stopped driving not go back train avoid traffic` |
| 4. Lemmatization (POS-aware) | `right stop drive not go back train avoid traffic` |

- Emojis converted to words so they survive as features: 😂 → `emoji_face_with_tears_of_joy`
- **Two text versions kept:** lexicons get lightly cleaned text (VADER uses CAPS, `!!!` and emojis), ML gets the fully processed text.

_📸 Screenshot: notebook Step 12 output_

---

## Slide 5 – Lexicon Analysis (VADER / TextBlob / AFINN)

| Lexicon | Score | Label rule |
|---|---|---|
| VADER | compound −1 to +1 | ≥ 0.05 pos · ≤ −0.05 neg · else neutral |
| TextBlob | polarity −1 to +1 | > 0 pos · < 0 neg · 0 neutral |
| AFINN | sum of word scores | > 0 pos · < 0 neg · 0 neutral |

### Sample outputs

| Comment | VADER | TextBlob | AFINN | True label |
|---|---|---|---|---|
| Just like America, PH is run by crooks. | +0.36 pos | 0.00 neu | +2 pos | **negative** |
| Why do ya ask ya best friend us for oil? | +0.81 pos | +1.00 pos | +4 pos | **negative** (mockery) |
| If America doesn't care about us why should we care about the sanctions… 😅😅 | +0.68 pos | 0.00 neu | +4 pos | **negative** |
| OH NO!!!! I'll have to deal with an AI IVR for customer service calls… 😂😂😂 | +0.87 pos | +0.14 pos | −1 neg | **negative** (sarcasm) |

### Sentiment distribution (all 2,988 comments)

| | VADER | TextBlob | AFINN | Majority vote |
|---|---|---|---|---|
| Negative | 39.8% | 24.5% | 42.3% | 37.3% |
| Neutral | 24.1% | 43.8% | 30.3% | 33.3% |
| Positive | 36.1% | 31.7% | 27.4% | 29.5% |

![Sentiment distribution](outputs/charts/sentiment_distribution.png)

- VADER and AFINN agree on **76%** of comments; TextBlob agrees with either only **55–58%**.
- TextBlob mostly scores adjectives, so *"All Trump's fault"* gets 0 (neutral).

---

## Slide 6 – ML-Based Analysis

### TF-IDF setup
- Unigrams + bigrams, `min_df=2`, sublinear TF → **720 features**
- **Stratified 80/20 split:** 400 train / 100 test
- Hyper-parameters tuned by **5-fold grid search on the training set only** (macro F1)
- **Logistic Regression:** `class_weight="balanced"`, best C = 1
- **Multinomial Naive Bayes:** best alpha = 0.05

### Results on the held-out test set (n = 100)

| Method | Accuracy | Precision | Recall | **Macro F1** |
|---|---|---|---|---|
| Majority baseline (always "negative") | 0.730 | 0.243 | 0.333 | 0.281 |
| **Logistic Regression** | 0.660 | 0.458 | 0.465 | **0.460** |
| Multinomial Naive Bayes | **0.760** | 0.492 | 0.432 | 0.440 |

**5-fold cross-validation on all 500 labels:** Logistic Regression F1 **0.482** vs. Naive Bayes **0.365**.

### Confusion matrix – Logistic Regression (test set)

| | pred. negative | pred. neutral | pred. positive |
|---|---|---|---|
| **actual negative** (73) | **55** | 11 | 7 |
| **actual neutral** (20) | 8 | **10** | 2 |
| **actual positive** (7) | 6 | 0 | **1** |

![Confusion matrix](outputs/confusion_matrix.png)

### Top words the model learned

| Class | Top features |
|---|---|
| Negative | 😂, america, corrupt, trump, not, usa, suffer, politician |
| Neutral | buy, 🤷, bicycle, oil, reduce, tax |
| Positive | good, president, pray, pbbm, god |

![Top words per class](outputs/charts/top_words_per_class.png)

---

## Slide 7 – Comparison & Discussion

### Which model is best? → **TF-IDF + Logistic Regression**

| Method (test set) | Accuracy | Macro F1 |
|---|---|---|
| **Logistic Regression** | 0.66 | **0.460** |
| Naive Bayes | 0.76 | 0.440 |
| AFINN | 0.54 | 0.445 |
| Lexicon majority vote | 0.49 | 0.418 |
| TextBlob | 0.46 | 0.412 |
| VADER | 0.48 | 0.395 |

- Highest macro F1 on both the test set (0.460) and cross-validation (0.482).
- The **only method whose predicted distribution matches reality** (73 / 21 / 6% predicted vs. 73 / 20 / 7% true).
- **Why not Naive Bayes (highest accuracy)?** It almost always says "negative" and **never predicts "positive"**. Always saying "negative" already gives 0.73 accuracy, so **macro F1** is the fairer metric.
- **AFINN is the best lexicon**, close to ML, and needs no training data.

![All confusion matrices](outputs/charts/confusion_matrices_all_methods.png)

### Emotional patterns in the domain
- **Overwhelmingly negative: ~73% negative, 20% neutral, 7% positive.**
- The negativity is mostly **anger and blame**, not sadness, aimed at two targets:
  - **External:** the US, Israel and Trump (*"All Trump's fault"*)
  - **Internal:** Philippine leaders, for corruption and poor planning (*"Corrupt leaders + greed oligarchs = poor country 😢"*)
- **Neutral** = practical suggestions (solar, EVs, bicycles, buying Russian oil).
- **Positive** = rare; prayers, hope, support for the president.
- **Framing matters:** the "…Offer Hope" video was 21% positive vs. 5–7% for the other large videos.

![Sentiment by video](outputs/charts/sentiment_by_video.png)

### Why lexicons failed
- **Sarcasm:** VADER scored **125 of 365** negative comments as *positive* (*"Thank you US and Israel"*).
- **Domain words:** *puppet*, *lapdog*, *vassal* aren't in general lexicons; *friend*, *help*, *care* read as positive even when mocking.
- **Emoji meaning flips:** VADER reads 😂 as joy; here it signals **mockery** (the model's strongest negative feature).

### Challenges
- Sarcasm and irony
- Taglish and slang lost in translation (*"humihithit pa nang shabu"* → *"still coughing"*)
- Class imbalance: only **34** positive examples
- Small labelled set (500) and a single annotator
- Sampling bias: 67% of comments come from Sky News and BBC (many foreign viewers)
- Three-class valence only: anger and fear are both "negative"

---

## Slide 8 – Conclusion + Relation to Affective Computing

### Conclusion
- Public reaction to the 2026 fuel crisis on YouTube is **overwhelmingly negative (~73%)**, driven by **anger and blame**, and expressed largely through **sarcasm and mocking emojis**.
- A domain-trained **TF-IDF + Logistic Regression** model captured this best.
- General-purpose lexicons misread about a **third of angry comments as positive**, because they score words, not intent.

### Relation to affective computing
Affective computing (Picard, 1997) is about systems that **recognise, interpret and respond to human emotion**. This project is the *recognition* step, applied to text.

1. **Emotion is often indirect.** People write *"Thank you USA 🙂"*, not "I am angry." Machines need context, not just dictionaries.
2. **Affect depends on context and culture.** 😂 can mean joy or contempt; Taglish needs local resources.
3. **Machines learn emotion from human judgement.** ML beat the lexicons only because humans labelled examples.
4. **Valence is only one dimension.** Separating anger (protests) from fear (fuel running out) would help decision-makers more.
5. **Ethics is part of the design.** Anonymisation, public sources and no interaction make affect monitoring acceptable.

**Practical value:** an affect-aware system could monitor crisis sentiment, flag surges of anger before strikes, and show which issues drive them.

---

## Slide 9 – References

- Hutto, C. J., & Gilbert, E. (2014). VADER: A parsimonious rule-based model for sentiment analysis of social media text. *Proceedings of the International AAAI Conference on Web and Social Media, 8*(1), 216–225.
- Nielsen, F. Å. (2011). A new ANEW: Evaluation of a word list for sentiment analysis in microblogs. *Proceedings of the ESWC2011 Workshop on Making Sense of Microposts*, 93–98.
- Loria, S. (2018). *TextBlob: Simplified text processing*. https://textblob.readthedocs.io/
- Picard, R. W. (1997). *Affective computing*. MIT Press.
- NLLB Team, Costa-jussà, M. R., et al. (2022). No language left behind: Scaling human-centered machine translation. *arXiv:2207.04672*.
- Pedregosa, F., et al. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research, 12*, 2825–2830.
- Bird, S., Klein, E., & Loper, E. (2009). *Natural language processing with Python*. O'Reilly Media.
- Liu, B. (2012). *Sentiment analysis and opinion mining*. Morgan & Claypool.
- Google. *YouTube Data API v3 documentation*. https://developers.google.com/youtube/v3
- Source videos: see Slide 3.
