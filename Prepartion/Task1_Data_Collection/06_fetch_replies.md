# Step 5 – `fetch_replies()`

*Notebook: cell 11 · Task: Task 1 – Data Collection*

## Code

```python
def fetch_replies(video_id, parent_id):
    rows, page_token = [], None
    while True:
        response = youtube.comments().list(
            part="snippet", parentId=parent_id, maxResults=100,
            pageToken=page_token, textFormat="plainText",
        ).execute()
        rows += [comment_row(video_id, item, "reply") for item in response.get("items", [])]
        page_token = response.get("nextPageToken")
        if not page_token:
            return rows
```

## Pseudocode (plain English)

```text
FUNCTION fetch_replies(video_id, parent_id)

    SET rows = empty list
    SET page_token = None   (start at the first page)

    REPEAT forever:
        SET response = ASK YouTube for up to 100 replies to comment parent_id,
                       on page page_token, as plain text

        FOR EACH item in response["items"]:
            ADD comment_row(video_id, item, "reply") to rows

        SET page_token = response["nextPageToken"]

        IF there is no page_token:
            RETURN rows

END FUNCTION


NOTE: never called in our run, because INCLUDE_REPLIES = False
```

## What it does
Downloads **all replies** under one top-level comment, 100 per request, following the page tokens.

> In our final run `INCLUDE_REPLIES = False`, so this function is **never called**. It is there so the option can be turned on.

## Line by line
| Code | Meaning |
|---|---|
| `rows, page_token = [], None` | Start with an empty list and no page token (= first page). |
| `while True:` | Keep requesting pages until there are none left. |
| `youtube.comments().list(parentId=..., maxResults=100, ...)` | API call: replies of comment `parent_id`, at most 100 at a time. |
| `rows += [comment_row(...) for item in ...]` | Convert each reply to a row (same privacy rules) and add it. |
| `page_token = response.get("nextPageToken")` | The token for the next page. If missing → last page → `return rows`. |

## Key concept: **pagination**
The API never returns everything at once. Each answer contains up to 100 items plus a `nextPageToken`. We send that token back to get the next 100.
