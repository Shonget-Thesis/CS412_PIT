# Step 14 – Summary charts and agreement

*Notebook: cell 37 · Task: Task 3 – Lexicon-Based Sentiment*

## Code

```python
fig, axes = plt.subplots(1, 3, figsize=(13, 3.6))
for ax, m, title in zip(axes, ["vader", "textblob", "afinn"], ["VADER", "TextBlob", "AFINN"]):
    counts = lex[f"{m}_label"].value_counts(normalize=True).reindex(LABELS) * 100
    ax.bar([l.capitalize() for l in LABELS], counts, color=[COLORS[l] for l in LABELS], width=0.6)
    for i, val in enumerate(counts):
        ax.text(i, val + 1, f"{val:.0f}%", ha="center")
    ax.set_title(title, loc="left", fontweight="bold")
    ax.set_ylim(0, 60)
    ax.spines[["top", "right"]].set_visible(False)
axes[0].set_ylabel("% of comments")
fig.suptitle("Sentiment distribution per lexicon (all comments)", x=0.01, ha="left", fontweight="bold")
fig.tight_layout()
fig.savefig("outputs/charts/lexicon_distribution.png", dpi=160)
plt.show()

fig, axes = plt.subplots(1, 3, figsize=(13, 3.4))
for ax, col, title in zip(axes, ["vader_compound", "textblob_polarity", "afinn_score"],
                          ["VADER compound", "TextBlob polarity", "AFINN score (clipped ±20)"]):
    ax.hist(lex[col].clip(-20, 20), bins=30, color="#6b6a64", edgecolor="white")
    ax.axvline(0, color="#2b2b29", linewidth=1)
    ax.set_title(title, loc="left")
    ax.spines[["top", "right"]].set_visible(False)
fig.suptitle("Polarity score distributions", x=0.01, ha="left", fontweight="bold")
fig.tight_layout()
fig.savefig("outputs/charts/lexicon_score_histograms.png", dpi=160)
plt.show()

names = {"vader_label": "VADER", "textblob_label": "TextBlob", "afinn_label": "AFINN"}
agree = pd.DataFrame({nb: {na: (lex[a] == lex[b]).mean() * 100 for a, na in names.items()} for b, nb in names.items()})
print("How often two lexicons give the same label (%):")
agree.round(0)
```

## Pseudocode (plain English)

```text
CHART 1: Sentiment distribution per lexicon

    CREATE 3 charts side by side

    FOR EACH lexicon (VADER, TextBlob, AFINN):
        COUNT the % of negative, neutral, and positive comments
        DRAW one bar per label in its color
        WRITE the % above each bar

    SAVE the chart as charts/lexicon_distribution.png


CHART 2: Score distributions

    CREATE 3 charts side by side

    FOR EACH score (VADER compound, TextBlob polarity, AFINN score):
        IF it is AFINN:
            LIMIT the scores to between -20 and +20 (easier to read)

        DRAW a histogram (how many comments got each score)
        DRAW a vertical line at 0

    SAVE the chart as charts/lexicon_score_histograms.png


TABLE: Agreement between lexicons

    FOR EACH pair of lexicons:
        CALCULATE the % of comments where both give the same label

    DISPLAY the agreement table
```

## What it does
Draws 2 charts and an agreement table:
1. `lexicon_distribution.png`: % negative/neutral/positive for each lexicon (bar charts)
2. `lexicon_score_histograms.png`: how the raw scores are spread (histograms)
3. Agreement table: how often two lexicons give the same label

## Line by line
| Code | Meaning |
|---|---|
| `plt.subplots(1, 3)` | One row of 3 charts. |
| `value_counts(normalize=True).reindex(LABELS) * 100` | % per label in a fixed order. |
| `ax.text(i, val + 1, f"{val:.0f}%")` | Writes the % above each bar. |
| `ax.spines[["top", "right"]].set_visible(False)` | Removes the box lines for a cleaner look. |
| `.clip(-20, 20)` | AFINN sums can be very large, so they are clipped for a readable histogram. |
| `ax.axvline(0)` | Vertical line at 0 (the neutral point). |
| `(lex[a] == lex[b]).mean() * 100` | % of comments where lexicons a and b give the same label. |

## Result
VADER and AFINN agree on **76%**; TextBlob agrees with either only **55–58%**.
