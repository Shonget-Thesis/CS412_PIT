# Step 7 – `detect()` (language detection)

*Notebook: cell 16 · Task: Task 2 – Preprocessing*

## Code

```python
# Common Filipino words. A comment containing any of these is treated as Tagalog/Taglish.
TAGALOG_WORDS = set("""
ang ng mga sa na ko mo ka ako siya hindi di yung lang naman po talaga kasi dito natin tayo
kayo sila nila wala walang ba pa rin nga si ni ito yan ano bakit paano sana kaya pero dahil
kung para pag kami namin nyo niyo ninyo akin atin lahat ganito ganyan mahal presyo gasolina
pasada tigil sobra grabe sobrang bayad pera gobyerno nasa ay ung
naku kawawa tapos dapat pwede puwede gusto alam tama mali sige oo nalang nlng lng nmn
""".split())
# Cebuano-only words -> translated as Cebuano instead of Tagalog.
CEBUANO_WORDS = set("dili naa kaayo unsa ngano gyud jud bitaw akong imong atong nimo nako diay usab karon".split())

# Languages the detector chooses between: (short code, NLLB model code)
LANGUAGES = {
    Language.ENGLISH: ("en", "eng_Latn"),
    Language.TAGALOG: ("tl", "tgl_Latn"),
    Language.SPANISH: ("es", "spa_Latn"),
    Language.INDONESIAN: ("id", "ind_Latn"),
    Language.MALAY: ("ms", "zsm_Latn"),
    Language.ITALIAN: ("it", "ita_Latn"),
    Language.FRENCH: ("fr", "fra_Latn"),
    Language.GERMAN: ("de", "deu_Latn"),
    Language.PORTUGUESE: ("pt", "por_Latn"),
    Language.VIETNAMESE: ("vi", "vie_Latn"),
    Language.RUSSIAN: ("ru", "rus_Cyrl"),
    Language.THAI: ("th", "tha_Thai"),
    Language.JAPANESE: ("ja", "jpn_Jpan"),
    Language.KOREAN: ("ko", "kor_Hang"),
    Language.CHINESE: ("zh", "zho_Hans"),
    Language.ARABIC: ("ar", "arb_Arab"),
    Language.HINDI: ("hi", "hin_Deva"),
}
CEBUANO = ("ceb", "ceb_Latn")
NO_TEXT = ("none", None)

detector = LanguageDetectorBuilder.from_languages(*LANGUAGES).build()


def detect(text):
    """Return (short_code, nllb_code) for one comment."""
    if not re.search(r"[^\W\d_]", text):                 # no letters at all (emoji only, numbers)
        return NO_TEXT
    top = detector.compute_language_confidence_values(text)[0]
    if not re.search(r"[A-Za-z]", text):                  # non-Latin script: detector is reliable
        return LANGUAGES[top.language]

    words = set(re.findall(r"[^\W\d_]+", text.lower()))
    if words & CEBUANO_WORDS:
        return CEBUANO
    if words & TAGALOG_WORDS:
        return LANGUAGES[Language.TAGALOG]
    if top.language != Language.ENGLISH and top.value >= 0.9 and len(words) >= 4:
        return LANGUAGES[top.language]
    return LANGUAGES[Language.ENGLISH]


detected = df["text"].map(detect)
df["language"] = detected.str[0]
df["nllb_code"] = detected.str[1]

print(df["language"].value_counts().to_string())
```

## Pseudocode (plain English)

```text
SET TAGALOG_WORDS = a set of common Tagalog words (ang, ng, mga, sa, po, ...)
SET CEBUANO_WORDS = a set of Cebuano-only words (dili, naa, kaayo, ...)

SET LANGUAGES = for each language the detector may choose:
    its short code and its translation-model code
    (example: Tagalog -> "tl", "tgl_Latn")
SET CEBUANO = ("ceb", "ceb_Latn")
SET NO_TEXT = ("none", None)

SET detector = a lingua detector that only chooses between LANGUAGES


FUNCTION detect(text)

    IF text has no letters at all (only emojis / numbers):
        RETURN NO_TEXT

    SET top = the detector's most likely language and its confidence

    IF text has no A-Z letters (Chinese, Japanese, Russian, ...):
        RETURN the codes of top's language
        (the detector is reliable for these writing systems)

    SET words = the set of all words in text, in lowercase

    IF any of words is in CEBUANO_WORDS:
        RETURN CEBUANO

    IF any of words is in TAGALOG_WORDS:
        RETURN the codes of Tagalog
        (Taglish also counts as Tagalog)

    IF top's language is NOT English
       AND top's confidence >= 0.9
       AND words has 4 or more words:
        RETURN the codes of top's language

    OTHERWISE:
        RETURN the codes of English

END FUNCTION


SET detected = detect(text) FOR EACH comment in df
SET df["language"]  = the first part of detected   (short code, e.g. "tl")
SET df["nllb_code"] = the second part of detected  (model code, e.g. "tgl_Latn")

DISPLAY how many comments there are per language
```

## What it does
Decides the language of every comment, so we know which ones to translate and **from which language**.

**Input:** comment text
**Output:** a pair `(short_code, nllb_code)`, e.g. `("tl", "tgl_Latn")`, `("en", "eng_Latn")`, `("none", None)`

## The rules, in order
| Line | Rule | Example → result |
|---|---|---|
| `if not re.search(r"[^\W\d_]", text)` | No letters at all | `😂😂😂` → `none` (kept as is) |
| `top = detector.compute_language_confidence_values(text)[0]` | Ask `lingua` for its most likely language and confidence | |
| `if not re.search(r"[A-Za-z]", text)` | Non-Latin script (Chinese, Japanese, Russian…), where the detector is reliable | `全世界应该…` → `zh` |
| `if words & CEBUANO_WORDS` | Contains a Cebuano-only word | `dili`, `kaayo` → `ceb` |
| `if words & TAGALOG_WORDS` | Contains a common Tagalog word | `Naka focus sa impeachment` → `tl` |
| `top.value >= 0.9 and len(words) >= 4` | Detector is ≥90% sure of another language **and** the comment has 4+ words | French sentence → `fr` |
| otherwise | English | `Insane` → `en` |

## Other parts of the cell
| Code | Meaning |
|---|---|
| `TAGALOG_WORDS = set(...split())` | Common Filipino words. A `set` makes lookups fast. Words that are also English (`at`, `may`, `man`) are **left out** on purpose. |
| `LANGUAGES = {Language.X: (short, nllb)}` | Maps each lingua language to our short code and the NLLB model's code (`tgl_Latn` = Tagalog in Latin script). |
| `LanguageDetectorBuilder.from_languages(*LANGUAGES).build()` | Builds the detector limited to these languages, which is faster and more accurate. |
| `words & TAGALOG_WORDS` | `&` on sets = intersection: are any comment words in the list? |
| `detected.str[0]`, `.str[1]` | Split the pair into two columns: `language` and `nllb_code`. |

## Possible teacher questions
- **Why not just use the detector?** It failed on short comments and Taglish: "Insane" and "F USA!" were detected as Tagalog. The word-list rules fix that.
- **Result?** 2,754 English, 180 Tagalog/Taglish, 26 other languages, 28 emoji-only.
