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
ASK YouTube for the details of all the videos in one request:
    - title
    - channel name
    - publish date
    - number of comments

SAVE each video's title
    (used later to show progress messages)

CREATE a table with one row per video:
    - video ID
    - title
    - channel
    - date published
    - number of comments
    (if a video hides its comment count, use 0)

SORT the table so the video with the most comments is first

DISPLAY the table

DISPLAY the total number of comments available across all videos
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
