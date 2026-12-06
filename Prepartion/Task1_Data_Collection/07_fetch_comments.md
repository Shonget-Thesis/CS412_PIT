# Step 5 – `fetch_comments()`

*Notebook: cell 11 · Task: Task 1 – Data Collection*

## Code

```python
def fetch_comments(video_id, limit):
    rows, count, page_token = [], 0, None
    while True:
        response = youtube.commentThreads().list(
            part="snippet", videoId=video_id, maxResults=100,
            pageToken=page_token, textFormat="plainText", order="time",
        ).execute()
        for thread in response.get("items", []):
            top = thread["snippet"]["topLevelComment"]
            rows.append(comment_row(video_id, top, "comment"))
            count += 1
            if INCLUDE_REPLIES and thread["snippet"].get("totalReplyCount", 0) > 0:
                rows += fetch_replies(video_id, top["id"])
            if limit is not None and count >= limit:
                return rows
        page_token = response.get("nextPageToken")
        if not page_token:
            return rows
```

## Pseudocode (plain English)

```text
FUNCTION fetch_comments(video_id, limit)

    CREATE an empty list of rows
    SET the counter to 0
    START at the first page

    REPEAT:
        ASK YouTube for up to 100 comments of the video, newest first

        FOR EACH comment:
            CONVERT it into a row
            ADD the row to the list
            INCREASE the counter by 1

            IF replies are switched on AND the comment has replies:
                GET the replies
                ADD them to the list

            IF the counter has reached the limit:
                RETURN the list of rows

        GET the next page token

        IF there is no next page:
            RETURN the list of rows

END FUNCTION
```

## What it does
The main downloader. Gets up to `limit` **top-level comments** of one video, 100 per request, using pagination.

**Input:** `video_id`, `limit` (1000, or `None` = all)
**Output:** a list of row dicts (made by `comment_row`)

## Line by line
| Code | Meaning |
|---|---|
| `rows, count, page_token = [], 0, None` | Results, how many comments so far, and the current page. |
| `youtube.commentThreads().list(...)` | A *comment thread* = one top-level comment + its replies. |
| `maxResults=100` | The API maximum per request. |
| `textFormat="plainText"` | Plain text instead of HTML. |
| `order="time"` | Newest first, so the 1,000-comment limit is applied in a predictable order. |
| `top = thread["snippet"]["topLevelComment"]` | The main comment of the thread. |
| `rows.append(comment_row(video_id, top, "comment"))` | Convert it to a row. |
| `if INCLUDE_REPLIES and totalReplyCount > 0` | Only fetch replies if the option is on **and** there are replies (saves quota). |
| `if limit is not None and count >= limit: return rows` | Stop as soon as the limit is reached. |
| `page_token = response.get("nextPageToken")` / `if not page_token: return rows` | Next page, or stop when there are no more. |

## Possible teacher questions
- **How do you get more than 100 comments?** Pagination with `nextPageToken`.
- **Quota cost?** 1 unit per page of 100, so ~30 requests ≈ 30 units in total.
