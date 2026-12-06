# Task 1 – Data Collection
**Goal:** collect at least 1,000 public YouTube comments about the Philippine fuel crisis and save them as a CSV, without any usernames or IDs.

**Output:** `outputs/raw_comments.csv`: 2,992 comments with the columns `comment_no, video_id, published_at, likes, text`.

**Flow:** install libraries → load the API key → list the videos → check comment counts → download the comments page by page → remove empty and spam comments.

Script version: `task1_collect_comments.py`.

## Files in this folder

| File | Notebook | Content |
|---|---|---|
| [01_Install_and_Import.md](01_Install_and_Import.md) | cells 2–3 | Step 1 – Install and import libraries |
| [02_Load_API_Key.md](02_Load_API_Key.md) | cell 5 | Step 2 – Load the YouTube API key |
| [03_extract_video_id.md](03_extract_video_id.md) | cell 7 | Step 3 – `extract_video_id()` and the settings |
| [04_Video_Overview.md](04_Video_Overview.md) | cell 9 | Step 4 – Check each video's comment count |
| [05_comment_row.md](05_comment_row.md) | cell 11 | Step 5 – `comment_row()` |
| [06_fetch_replies.md](06_fetch_replies.md) | cell 11 | Step 5 – `fetch_replies()` |
| [07_fetch_comments.md](07_fetch_comments.md) | cell 11 | Step 5 – `fetch_comments()` |
| [08_Download_Loop_and_Save.md](08_Download_Loop_and_Save.md) | cell 12 | Step 5 – Download loop and save `raw_comments.csv` |
| [09_Remove_Empty_and_Spam.md](09_Remove_Empty_and_Spam.md) | cell 14 | Step 6 – Remove empty and spam comments |
