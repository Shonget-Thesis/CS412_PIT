# Step 4 – Check each video's comment count

*Notebook: cell 9 · Task: Task 1 – Data Collection*

## Code

```python
response = youtube.videos().list(part="snippet,statistics", id=",".join(video_ids)).execute()

VIDEO_TITLES = {item["id"]: item["snippet"]["title"] for item in response["items"]}
overview = pd.DataFrame([
    {
        "video_id": item["id"],
        "title": item["snippet"]["title"],
        "channel": item["snippet"]["channelTitle"],
        "published": item["snippet"]["publishedAt"][:10],
        "comments": int(item["statistics"].get("commentCount", 0)),
    }
    for item in response["items"]
]).sort_values("comments", ascending=False)

display(overview)
print(f"Total comments available: {overview['comments'].sum():,}")
```

## Pseudocode (plain English)

```text
SET response = ASK YouTube for the "snippet" and "statistics"
               of every video in video_ids (one request, IDs joined by commas)
    - snippet    = title, channel name, publish date
    - statistics = view, like and comment counts


SET VIDEO_TITLES = empty dictionary

FOR EACH item in response["items"]:
    SET VIDEO_TITLES[item's ID] = item's title


SET overview = a new table, built like this:

    FOR EACH item in response["items"]:
        CREATE one row:
            - "video_id"  = item's ID
            - "title"     = item's title
            - "channel"   = item's channel name
            - "published" = the first 10 characters of the publish date (YYYY-MM-DD)
            - "comments"  = item's comment count as a number (0 if missing)

    SORT the rows by "comments", largest first


DISPLAY overview

DISPLAY "Total comments available:" + the sum of the "comments" column
```

## What it does
Before downloading, asks the API for each video's **title, channel, date and comment count**. This shows whether we can reach 1,000 comments.

## Line by line
| Code | Meaning |
|---|---|
| `youtube.videos().list(part="snippet,statistics", id=...)` | One API call for all videos (IDs joined by commas). `snippet` = title/channel/date, `statistics` = counts. Costs **1 quota unit**. |
| `.execute()` | Actually sends the request and returns a Python dict (the JSON response). |
| `VIDEO_TITLES = {...}` | Dict comprehension: video ID → title, used later in progress messages. |
| `pd.DataFrame([...])` | Builds a table with one row per video. |
| `.get("commentCount", 0)` | Some videos hide the count, so default to 0 instead of crashing. |
| `.sort_values("comments", ascending=False)` | Most-commented video first. |

## Possible teacher questions
- **What is the quota?** 10,000 free units per day. The whole collection used only about 30.
