# Step 3 – `extract_video_id()` and the settings

*Notebook: cell 7 · Task: Task 1 – Data Collection*

## Code

```python
VIDEOS = [
    "https://www.youtube.com/watch?v=T0gHkSh2ExE",
    "https://www.youtube.com/watch?v=akdVN7HTQN8",
    "https://www.youtube.com/watch?v=hHIcYvg1PlA",
    "https://www.youtube.com/watch?v=PRQ9_Hu-bXk",
    "https://www.youtube.com/watch?v=jhKxOzdd_cY",
    "https://www.youtube.com/watch?v=CRU2RoTSFVA",
    "https://www.youtube.com/watch?v=ltm23zexfHk",
    "https://www.youtube.com/watch?v=CwsGTa_QZiM",
    "https://www.youtube.com/shorts/WeQSKsZuhmI",
    "https://www.youtube.com/watch?v=VavXBDH7N0w",
]

MAX_COMMENTS_PER_VIDEO = 1000   # None = every comment
INCLUDE_REPLIES = False
MIN_TOTAL_COMMENTS = 1000       # the project's minimum dataset size


def extract_video_id(value):
    """Accept a full YouTube URL, a youtu.be link, a Shorts link, or a bare ID."""
    patterns = [
        r"(?:v=)([A-Za-z0-9_-]{11})",
        r"youtu\.be/([A-Za-z0-9_-]{11})",
        r"shorts/([A-Za-z0-9_-]{11})",
        r"embed/([A-Za-z0-9_-]{11})",
    ]
    for pattern in patterns:
        match = re.search(pattern, value)
        if match:
            return match.group(1)
    if re.fullmatch(r"[A-Za-z0-9_-]{11}", value):
        return value
    raise ValueError(f"Could not find a video ID in: {value}")


video_ids = list(dict.fromkeys(extract_video_id(v) for v in VIDEOS))  # removes duplicates
print(f"{len(video_ids)} videos:", video_ids)
```

## Pseudocode (plain English)

```text
SET VIDEOS = the list of the 10 YouTube links

SET MAX_COMMENTS_PER_VIDEO = 1000   (take at most 1,000 from EACH video)
SET INCLUDE_REPLIES = False         (do not collect replies)
SET MIN_TOTAL_COMMENTS = 1000       (minimum for the WHOLE dataset)


FUNCTION extract_video_id(value)

    SET patterns = a list of YouTube link patterns:
        - Regular YouTube URL   (watch?v=ID)
        - Shortened YouTube URL (youtu.be/ID)
        - YouTube Shorts URL    (shorts/ID)
        - Embedded YouTube URL  (embed/ID)

    FOR EACH pattern in patterns:
        CHECK if value matches the pattern

        IF a match is found:
            EXTRACT the 11-character video ID
            RETURN the video ID

    CHECK if value is already an 11-character video ID

    IF it is:
        RETURN value

    OTHERWISE:
        DISPLAY an error because no valid video ID was found

END FUNCTION


SET video_ids = extract_video_id(v) FOR EACH link v in VIDEOS
REMOVE duplicate IDs from video_ids (keeping the original order)

DISPLAY the number of videos and video_ids
```

## What it does
Lists the 10 news videos and the collection settings. `extract_video_id()` turns any YouTube link into the 11-character **video ID** that the API needs.

## The function
**Input:** a string, e.g. `"https://www.youtube.com/shorts/WeQSKsZuhmI"`
**Output:** `"WeQSKsZuhmI"`

| Code | Meaning |
|---|---|
| `patterns = [...]` | Regular expressions for the 4 link styles: `watch?v=ID`, `youtu.be/ID`, `shorts/ID`, `embed/ID`. |
| `[A-Za-z0-9_-]{11}` | A video ID is exactly 11 characters: letters, digits, `_` or `-`. |
| `re.search(pattern, value)` → `match.group(1)` | Finds the pattern anywhere in the link and returns the part in brackets (the ID). |
| `re.fullmatch(...)` | If the input is already a bare ID, return it as is. |
| `raise ValueError` | Anything else is an invalid link → stop with a clear message. |

## The settings
| Setting | Value | Why |
|---|---|---|
| `MAX_COMMENTS_PER_VIDEO` | 1000 | Stops one big video from dominating the dataset. |
| `INCLUDE_REPLIES` | False | Replies are mostly personal arguments between users (ethics: sensitive topic). |
| `MIN_TOTAL_COMMENTS` | 1000 | The project's minimum dataset size. |

`list(dict.fromkeys(...))` removes duplicate IDs **while keeping the order** (a `set` would lose the order).

## Possible teacher questions
- **What is a regular expression?** A text pattern. `(?:v=)` matches "v=" without capturing it; `( ... )` captures the ID.
