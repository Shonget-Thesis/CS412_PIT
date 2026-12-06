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
all_rows = []
FOR EACH video_id IN video_ids:
    TRY:
        rows = fetch_comments(video_id, MAX_COMMENTS_PER_VIDEO)
    EXCEPT HttpError:
        PRINT "FAILED" + reason
        SKIP to next video
    PRINT video_id, len(rows), title
    all_rows += rows

raw = TABLE(all_rows)
REMOVE duplicate comment_id
raw.comment_no = 0, 1, 2, ...
raw = KEEP comment_no, video_id, published_at, likes, text   // comment_id dropped

SAVE raw -> outputs/raw_comments.csv
IF len(raw) >= MIN_TOTAL_COMMENTS:
    PRINT "Minimum reached"
ELSE:
    PRINT "Under 1,000"
SHOW first rows of raw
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
