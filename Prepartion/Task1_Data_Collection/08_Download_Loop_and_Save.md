# Step 5 – Download loop and save `raw_comments.csv`

*Notebook: cell 12 · Task: Task 1 – Data Collection*

## Code

```python
all_rows = []
for video_id in video_ids:
    try:
        rows = fetch_comments(video_id, MAX_COMMENTS_PER_VIDEO)
    except HttpError as e:
        reason = e.error_details[0].get("reason") if e.error_details else e.resp.status
        print(f"{video_id}: FAILED ({reason}) - comments may be disabled")
        continue
    print(f"{video_id}: {len(rows):5d} comments  |  {VIDEO_TITLES.get(video_id, '')[:70]}")
    all_rows += rows

raw = pd.DataFrame(all_rows).drop_duplicates(subset="comment_id").reset_index(drop=True)
raw.insert(0, "comment_no", range(len(raw)))
raw = raw[["comment_no", "video_id", "published_at", "likes", "text"]]   # drop the comment ID

# TASK 1 DELIVERABLE  (utf-8-sig: Excel shows emojis correctly)
raw.to_csv("outputs/raw_comments.csv", index=False, encoding="utf-8-sig")

print(f"\nCollected {len(raw):,} comments -> outputs/raw_comments.csv")
print("Minimum of 1,000 reached ✅" if len(raw) >= MIN_TOTAL_COMMENTS
      else "⚠️ Under 1,000 - add more videos in Step 3")
raw.head()
```

## Pseudocode (plain English)

```text
SET all_rows = empty list

FOR EACH video_id in video_ids:

    TRY:
        SET rows = fetch_comments(video_id, MAX_COMMENTS_PER_VIDEO)

    IF YouTube returns an error (HttpError):
        SET reason = the error's reason (e.g. "commentsDisabled") or its status code
        DISPLAY "<video_id>: FAILED (<reason>) - comments may be disabled"
        SKIP to the next video

    DISPLAY video_id, the number of rows, and the first 70 characters of its title
    ADD rows to all_rows

END FOR


SET raw = a table made from all_rows
REMOVE rows that have the same "comment_id"
RENUMBER the rows from 0

INSERT a first column "comment_no" = 0, 1, 2, ...

KEEP only these columns of raw:
    - comment_no
    - video_id
    - published_at
    - likes
    - text
    ("comment_id" is dropped here, so it is never saved)

SAVE raw as outputs/raw_comments.csv  (utf-8-sig, so Excel shows emojis)

DISPLAY "Collected <number> comments -> outputs/raw_comments.csv"

IF the number of rows >= MIN_TOTAL_COMMENTS:
    DISPLAY "Minimum of 1,000 reached ✅"
OTHERWISE:
    DISPLAY "⚠️ Under 1,000 - add more videos in Step 3"

SHOW the first 5 rows of raw
```

## What it does
Calls `fetch_comments()` for every video, combines the results, removes duplicates and the comment ID, and saves the **Task 1 deliverable**.

## Line by line
| Code | Meaning |
|---|---|
| `for video_id in video_ids:` | One video at a time. |
| `try: ... except HttpError` | If one video fails (e.g. comments turned off), print the reason and **continue** with the next video instead of crashing. |
| `e.error_details[0].get("reason")` | The API's reason text, e.g. `commentsDisabled`. |
| `drop_duplicates(subset="comment_id")` | Same comment collected twice → keep one. |
| `raw.insert(0, "comment_no", range(len(raw)))` | Our own anonymous row number 0, 1, 2, … used to link all later files. |
| `raw[["comment_no", "video_id", "published_at", "likes", "text"]]` | Keep only these columns, so **`comment_id` is dropped and never saved**. |
| `encoding="utf-8-sig"` | UTF-8 with a BOM, so Excel shows emojis and Tagalog characters correctly. |

## Result
2,992 comments from 10 videos → `outputs/raw_comments.csv`.
