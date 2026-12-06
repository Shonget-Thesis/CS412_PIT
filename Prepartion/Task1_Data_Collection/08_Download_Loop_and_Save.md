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
CREATE an empty list for all comments

FOR EACH video:
    TRY to collect its comments using fetch_comments (up to 1,000)

    IF YouTube returns an error (for example, comments are turned off):
        DISPLAY "FAILED" and the reason
        SKIP this video and continue with the next one

    DISPLAY how many comments were collected and the video title
    ADD the comments to the list

END FOR

CREATE a table from all collected comments

REMOVE duplicate comments (same comment ID)

ADD a column "comment_no" numbered 0, 1, 2, ...
    (our own anonymous number for each comment)

KEEP only these columns:
    - comment_no
    - video_id
    - published_at
    - likes
    - text
    (the comment ID is dropped here, so it is never saved)

SAVE the table as outputs/raw_comments.csv

IF there are at least 1,000 comments:
    DISPLAY "Minimum of 1,000 reached"

OTHERWISE:
    DISPLAY a warning to add more videos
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
