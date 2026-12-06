# Step 15 – Load the manually labelled comments

*Notebook: cell 40 · Task: Task 4 – ML-Based Sentiment Analysis*

## Code

```python
if not os.path.exists("labeled_sample.csv"):
    from google.colab import files
    print("Upload labeled_sample.csv")
    files.upload()

gold = pd.read_csv("labeled_sample.csv")[["comment_no", "label"]]
data = (gold.merge(clean[["comment_no", "processed_text"]], on="comment_no")
            .merge(lex[["comment_no", "vader_label", "textblob_label", "afinn_label", "lexicon_majority"]],
                   on="comment_no"))
print(f"{len(data)} labelled comments")
data["label"].value_counts().to_frame("comments").assign(share=lambda d: (d.comments / len(data) * 100).round(1))
```

## Pseudocode (plain English)

```text
IF the file labeled_sample.csv does not exist:
    ASK the user to upload it

LOAD the 500 manual labels (comment number and label)

JOIN the labels with the cleaned text (processed_text),
    matching them by comment number

JOIN the result with the four lexicon labels,
    matching them by comment number

DISPLAY "500 labelled comments"

DISPLAY how many comments are negative, neutral, and positive, and their %
```

## What it does
Loads the 500 **manually labelled** comments (the **ground truth**) and joins them with the ML text and the lexicon labels.

## Line by line
| Code | Meaning |
|---|---|
| `files.upload()` | In Colab, asks you to upload `labeled_sample.csv` if it's missing. |
| `pd.read_csv("labeled_sample.csv")[["comment_no", "label"]]` | Only the ID and the human label are needed. |
| `.merge(clean[...], on="comment_no")` | Adds `processed_text` (the ML input) by matching `comment_no`. |
| `.merge(lex[...], on="comment_no")` | Adds the 4 lexicon labels, so every method is graded on the same comments. |
| `.assign(share=...)` | Adds the % column. |

## The labels
| Label | Count | Meaning |
|---|---|---|
| negative | 365 (73.0%) | anger, blame, mockery, sarcasm, fear, sadness, criticism |
| neutral | 101 (20.2%) | questions, facts, suggestions without emotion |
| positive | 34 (6.8%) | praise, hope, gratitude, prayers, encouragement |

## Possible teacher questions
- **Why do you need manual labels?** Supervised ML needs correct answers to learn from, and every method needs a reference to be graded against.
- **How were they sampled?** 500 random comments (`random_state=42`), emoji-only excluded. Sarcasm was labelled by its **intended** meaning.
- **The data is imbalanced (73% negative). How did you handle it?** `class_weight="balanced"`, a stratified split, and **macro F1** as the main metric.
