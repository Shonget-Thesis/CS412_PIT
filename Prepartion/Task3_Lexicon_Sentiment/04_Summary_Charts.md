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
-- Chart 1: label distribution per lexicon --

CREATE a figure with 3 charts side by side

FOR EACH lexicon m (vader, textblob, afinn) and its chart ax:
    SET counts = the % of negative, neutral, positive in m's label column
    DRAW one bar per label in its color (COLORS)

    FOR EACH bar:
        WRITE its % just above the bar

    SET the chart title to the lexicon name
    SET the y-axis from 0 to 60
    HIDE the top and right border lines

SET the first chart's y-axis label to "% of comments"
SET the figure title to "Sentiment distribution per lexicon (all comments)"
SAVE the figure as outputs/charts/lexicon_distribution.png
SHOW the figure


-- Chart 2: score histograms --

CREATE a figure with 3 charts side by side

FOR EACH score column (vader_compound, textblob_polarity, afinn_score) and its chart ax:
    LIMIT the scores to between -20 and +20
        (only changes AFINN, the others are already -1 to +1)
    DRAW a histogram with 30 bins
    DRAW a vertical line at 0
    SET the chart title
    HIDE the top and right border lines

SET the figure title to "Polarity score distributions"
SAVE the figure as outputs/charts/lexicon_score_histograms.png
SHOW the figure


-- Agreement table --

SET names = vader_label -> "VADER", textblob_label -> "TextBlob", afinn_label -> "AFINN"

SET agree = a table where, FOR EACH pair of lexicons (a, b):
    cell = % of comments where a's label equals b's label

DISPLAY "How often two lexicons give the same label (%):"
DISPLAY agree, rounded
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
