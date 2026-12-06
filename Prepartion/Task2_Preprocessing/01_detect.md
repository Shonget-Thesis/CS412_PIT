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
TAGALOG_WORDS = {ang, ng, mga, sa, po, ...}
CEBUANO_WORDS = {dili, naa, kaayo, ...}
LANGUAGES = {language: (short code, NLLB code)}    // e.g. Tagalog: ("tl", "tgl_Latn")
CEBUANO = ("ceb", "ceb_Latn")
NO_TEXT = ("none", None)
detector = lingua detector(LANGUAGES)

FUNCTION detect(text):
    IF text has no letters:
        RETURN NO_TEXT
    top = detector's best guess + confidence
    IF text has no A-Z letters:               // Chinese, Japanese, ...
        RETURN top.language
    words = lowercase words of text
    IF words IN CEBUANO_WORDS:
        RETURN CEBUANO
    IF words IN TAGALOG_WORDS:
        RETURN Tagalog
    IF top != English AND top.confidence >= 0.9 AND len(words) >= 4:
        RETURN top.language
    RETURN English
END FUNCTION

detected = detect(text) FOR EACH comment IN df
df.language  = detected[0]
df.nllb_code = detected[1]
PRINT count per language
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
