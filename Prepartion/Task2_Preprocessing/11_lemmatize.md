# Step 12 – `lemmatize()`

*Notebook: cell 29 · Task: Task 2 – Preprocessing*

## Code

```python
LEMMATIZER = WordNetLemmatizer()
POS_MAP = {"J": wordnet.ADJ, "V": wordnet.VERB, "N": wordnet.NOUN, "R": wordnet.ADV}


def lemmatize(tokens):
    tagged = nltk.pos_tag(tokens)
    return [LEMMATIZER.lemmatize(w, POS_MAP.get(tag[0], wordnet.NOUN)) for w, tag in tagged]
```

## Pseudocode (plain English)

```text
CREATE the WordNet lemmatizer

CREATE a table of word types:
    - J means adjective
    - V means verb
    - N means noun
    - R means adverb


FUNCTION lemmatize(tokens)

    TAG each word with its word type
        (example: "stopped" is tagged as a past-tense verb)

    FOR EACH word:
        FIND its word type
            (use noun if the type is unknown)

        CHANGE the word into its dictionary form for that type
            (example: stopped becomes stop, prices becomes price)

    RETURN the list of changed words

END FUNCTION
```

## What it does
Reduces each word to its **dictionary form (lemma)** using its part of speech.

**Example:** `["stopped", "driving", "prices"]` → `["stop", "drive", "price"]`

## Line by line
| Code | Meaning |
|---|---|
| `nltk.pos_tag(tokens)` | Tags each word's part of speech, e.g. `("stopped", "VBD")` = past-tense verb. |
| `tag[0]` | First letter of the tag: `J` adjective, `V` verb, `N` noun, `R` adverb. |
| `POS_MAP.get(tag[0], wordnet.NOUN)` | Convert to WordNet's format; default = noun. |
| `LEMMATIZER.lemmatize(w, pos)` | Returns the lemma for that part of speech. |

## Possible teacher questions
- **Why pass the POS?** Without it WordNet assumes a noun, so "driving" would stay "driving". With `VERB` it becomes "drive".
- **Lemmatization vs stemming?** Stemming just chops endings ("studies" → "studi"); lemmatization returns a real word ("study").
- **Why lemmatize at all?** "price", "prices" and "priced" become one feature, which helps a small training set (400 comments).
