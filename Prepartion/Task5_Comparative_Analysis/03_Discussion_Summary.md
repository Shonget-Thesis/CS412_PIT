# Step 19 – Discussion: answers to say out loud

*Notebook: cells 51–52 · Task: Task 5 – Comparative Analysis*

*(No code: this is the written discussion at the end of the notebook. Short answers to memorise.)*

## Q1. Which method performed best?
**TF-IDF + Logistic Regression**: macro F1 **0.48** (5-fold CV) and **0.46** (test set). It is the only method whose predicted distribution matches the manual labels (73/21/6 vs 73/20/7). AFINN is the best lexicon (≈0.44), then VADER, then TextBlob.

## Q2. Why did lexicons differ from ML?
Lexicons count words; people express meaning. Sarcasm, positive words in negative sentences, domain insults and mocking emojis all fool them. ML learns these from labelled examples (e.g. 😂 = negative).

## Q3. Strengths and weaknesses
| | Lexicon | ML |
|---|---|---|
| + | No training data needed; transparent; fast; works on any topic | Learns domain words, sarcasm patterns and emoji meaning; best scores |
| − | Misses sarcasm and context; English-only; general vocabulary | Needs manual labels (slow); only 500 here; weak on rare classes (34 positives) |

## Q4. Why are all scores modest (F1 < 0.5)?
Hard data: sarcastic, political, partly machine-translated, very imbalanced (only 34 positive examples), and a small training set.

## Relation to affective computing
Affective computing (Picard, 1997) = systems that **recognise, interpret and respond to human emotion**. This project is the *recognition* part, using text as the signal. It shows that emotion is often expressed **indirectly** (sarcasm, emojis), so context matters more than single words.

## Improvements you can mention
- More labelled data (especially positive) and several annotators (inter-annotator agreement, e.g. Cohen's kappa).
- A transformer model (e.g. a multilingual BERT) that understands Tagalog directly, without translation.
- A domain-specific lexicon (puppet, lapdog, 😂 as negative).
