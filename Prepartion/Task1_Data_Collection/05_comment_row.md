# Step 5 – `comment_row()`

*Notebook: cell 11 · Task: Task 1 – Data Collection*

## Code

```python
import re
HANDLE = re.compile(r"(?<![\w@])@[A-Za-z][\w.\-]{2,}")   # @username (timestamps like @2:56 are kept)


def comment_row(video_id, item, comment_type):
    s = item["snippet"]
    # authorDisplayName, authorChannelUrl and authorProfileImageUrl are deliberately NOT read
    return {
        "video_id": video_id,
        "comment_id": item["id"],          # only used to drop duplicates, never saved
        "type": comment_type,
        "published_at": s.get("publishedAt"),
        "likes": s.get("likeCount", 0),
        "text": HANDLE.sub("@user", s.get("textOriginal") or ""),
    }
```

## Pseudocode (plain English)

```text
CREATE a pattern that finds @usernames in text


FUNCTION comment_row(video_id, item, comment_type)

    GET the comment details from the item

    CREATE a row with:
        - video ID
        - comment ID (only for removing duplicates)
        - type (comment or reply)
        - date posted
        - number of likes
        - comment text, with @usernames replaced by "@user"

    RETURN the row

END FUNCTION


NOTE: the author's name, channel and photo are never read
```

## What it does
Turns **one comment from the API response** into **one row** of our table. This is where the **ethics rules** are enforced.

**Input:** `video_id`, the API `item` (one comment), and `comment_type` (`"comment"` or `"reply"`)
**Output:** a dict, i.e. one row of the dataset

## Line by line
| Code | Meaning |
|---|---|
| `HANDLE = re.compile(...)` | Pattern for `@usernames` inside comment text. `(?<![\w@])` = not preceded by a letter or `@` (so emails aren't matched); `[A-Za-z]` = must start with a letter, so timestamps like `@2:56` are **not** masked. |
| `s = item["snippet"]` | The comment's data lives in the `snippet` field. |
| *(comment)* author fields NOT read | `authorDisplayName`, `authorChannelUrl` and `authorProfileImageUrl` are **never touched**, so no names are collected. |
| `"comment_id": item["id"]` | Kept only in memory, to remove duplicates. It is dropped before saving. |
| `s.get("likeCount", 0)` | `.get` with a default, so missing values don't crash. |
| `HANDLE.sub("@user", ...)` | Replaces every mentioned username with `@user` (anonymisation). |
| `textOriginal or ""` | Uses the original text; `or ""` handles `None`. |

## Possible teacher questions
- **How did you protect privacy?** No author name, channel or photo is read; the comment ID is never saved; `@mentions` are masked as `@user`.
- **Why `textOriginal` and not `textDisplay`?** `textDisplay` contains HTML formatting; `textOriginal` is the plain text the user typed.
