# Step 2 – Load the YouTube API key

*Notebook: cell 5 · Task: Task 1 – Data Collection*

## Code

```python
try:
    from google.colab import userdata
    API_KEY = userdata.get("YOUTUBE_API_KEY")
except Exception:
    from getpass import getpass
    API_KEY = getpass("Paste your YouTube API key (hidden): ")

youtube = build("youtube", "v3", developerKey=API_KEY)
print("API key loaded:", "yes" if API_KEY else "NO - see the instructions above")
```

## Pseudocode (plain English)

```text
TRY:
    IMPORT userdata from google.colab
    SET API_KEY = the Colab secret named "YOUTUBE_API_KEY"

IF that fails (not running in Colab):
    IMPORT getpass
    SET API_KEY = ASK the user to paste the key (the typing is hidden)

SET youtube = BUILD the YouTube Data API v3 client using API_KEY

IF API_KEY has a value:
    DISPLAY "API key loaded: yes"
OTHERWISE:
    DISPLAY "API key loaded: NO - see the instructions above"
```

## What it does
Reads the YouTube Data API key **without writing it in the notebook**, then creates the `youtube` client used by every later API call.

## Line by line
| Code | Meaning |
|---|---|
| `from google.colab import userdata` | Colab's *Secrets* panel (the 🔑 icon). The key is stored there, not in the code. |
| `userdata.get("YOUTUBE_API_KEY")` | Reads the secret named `YOUTUBE_API_KEY`. |
| `except Exception:` → `getpass(...)` | If not running in Colab (or no secret), ask for the key with hidden typing. |
| `build("youtube", "v3", developerKey=API_KEY)` | Creates the API client for YouTube Data API **v3**. |

## Possible teacher questions
- **Why hide the key?** So the notebook can be shared/submitted without leaking it. A leaked key can be abused and uses up our quota.
- **Is this scraping?** No. It is Google's official, documented API with a read-only key. That satisfies the ethics rule "allowed methods only".
