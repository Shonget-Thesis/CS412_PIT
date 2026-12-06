# Step 18 – Predict every comment and compare distributions

*Notebook: cell 49 · Task: Task 5 – Comparative Analysis*

## Code

```python
# Re-train the best model on all 500 labels and apply it to every comment
final_model = fitted[best].fit(X, y)
pred = clean[["comment_no", "video_id", "text_en"]].copy()
pred["ml_label"] = final_model.predict(clean["processed_text"])
pred.to_csv("outputs/ml_predictions.csv", index=False, encoding="utf-8-sig")

dists = {"Manual labels (500)": gold["label"], "VADER": lex["vader_label"], "TextBlob": lex["textblob_label"],
         "AFINN": lex["afinn_label"], f"ML ({best.split()[0]})": pred["ml_label"]}
pct = pd.DataFrame({k: v.value_counts(normalize=True) * 100 for k, v in dists.items()}).reindex(LABELS).fillna(0)

fig, ax = plt.subplots(figsize=(9, 4))
left = np.zeros(len(pct.columns))
for lab in LABELS:
    ax.barh(pct.columns, pct.loc[lab], left=left, color=COLORS[lab], label=lab.capitalize(), edgecolor="white", height=0.6)
    for i, (l, val) in enumerate(zip(left, pct.loc[lab])):
        if val >= 6:
            ax.text(l + val / 2, i, f"{val:.0f}%", ha="center", va="center",
                    color="white" if lab != "neutral" else "black", fontweight="bold")
    left += pct.loc[lab].values
ax.invert_yaxis(); ax.set_xlim(0, 100); ax.set_xlabel("% of comments")
ax.set_title("Sentiment distribution: manual labels vs. each method", loc="left", fontweight="bold")
ax.legend(ncol=3, loc="upper left", bbox_to_anchor=(0, -0.15), frameon=False)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("outputs/charts/sentiment_distribution.png", dpi=160)
plt.show()
pct.round(1)
```

## Pseudocode (plain English)

```text
SET final_model = fitted[best] RETRAINED on all 500 labelled comments (X, y)

SET pred = a copy of clean with the columns comment_no, video_id, text_en
SET pred["ml_label"] = final_model's prediction for every comment's processed_text
SAVE pred as outputs/ml_predictions.csv


SET dists = the label column of each source:
    - "Manual labels (500)"       = gold's labels
    - "VADER", "TextBlob", "AFINN" = lex's label columns
    - "ML (Logistic)"             = pred's ml_label

SET pct = a table of the % of negative, neutral, positive for each source
    (0 where a label never appears)


CREATE a figure
SET left = 0 for every source   (where the next part of each bar starts)

FOR EACH label lab (negative, neutral, positive):
    DRAW one horizontal bar part per source:
        width = pct of lab, starting at left, in lab's color

    FOR EACH source:
        IF the part is at least 6% wide:
            WRITE its % in the middle of the part
            (white text, except black on the gray neutral part)

    INCREASE left by pct of lab

PUT the first source at the top
SET the x-axis from 0 to 100 and label it "% of comments"
SET the title, put the legend below the chart, hide the top and right border lines
SAVE the figure as outputs/charts/sentiment_distribution.png
SHOW the figure

DISPLAY pct, rounded
```

## What it does
1. **Re-trains** the best model (Logistic Regression) on **all 500** labels.
2. Predicts the sentiment of **all ~2,988 comments** → `outputs/ml_predictions.csv`.
3. Draws a stacked bar chart comparing the % negative/neutral/positive of the manual labels vs every method.

## Line by line
| Code | Meaning |
|---|---|
| `fitted[best].fit(X, y)` | Final model: same settings, now trained on all 500 (more data = better model). |
| `final_model.predict(clean["processed_text"])` | Applies it to every comment, not just the labelled ones. |
| `dists = {...}` | The label column of each method. |
| `value_counts(normalize=True) * 100` | % per label. |
| `ax.barh(..., left=left)` | Horizontal **stacked** bars: each label starts where the previous one ended. |
| `if val >= 6:` | Only write the % on segments wide enough to read. |

## Result
| | Negative | Neutral | Positive |
|---|---|---|---|
| Manual labels | 73% | 20% | 7% |
| **ML (Logistic Regression)** | **73%** | **21%** | **6%** |
| VADER | 40% | 24% | 36% |
| AFINN | 42% | 30% | 27% |
| TextBlob | 25% | 44% | 32% |

**Only the ML model reproduces the real distribution.** The lexicons heavily over-predict positive.

## Possible teacher questions
- **Why re-train before predicting everything?** Testing is done; now we want the strongest model, so it learns from all available labels.
- **What is the overall public sentiment?** Strongly **negative** (~73%): anger, blame and mockery about the fuel crisis.
