# Punjabi & Hindi Romanizer

Rule-based Punjabi (Gurmukhi) and Hindi (Devanagari) → casual Roman transliteration,
with a web UI and .srt subtitle support. The language is picked per word from its script,
so mixed text works.

```
ਮੈਂ ਤੈਨੂੰ ਕਿਹਾ ਸੀ ਕਿ ਉਹ ਸ਼ਹਿਰ ਗਿਆ ਹੋਇਆ ਹੈ।   ->  main tainu keha si ki oh shehar geya hoya hai.
मुझे नहीं पता कि वह कहाँ रहता है।           ->  mujhe nahi pata ki woh kahan rehta hai.
```

## Layout

```
romanizer/
  engine.py           convert() / convert_word(): the pipeline
  languages.py        registry of language packs, script detection
  script.py           what a language pack describes (Alphabet), vowel codes
  syllables.py        word -> syllables (parse) and back to text (emit), any script
  common_rules.py     rules shared by both languages (schwa deletion, vowel glides)
  punjabi/            Punjabi pack: alphabet.py, rules.py, built-ins in __init__.py
  hindi/              Hindi pack:   alphabet.py, rules.py, built-ins in __init__.py
  lexicon.py          exception lists: phrase matching, file upload parsing
  casing.py           capital letters after . ? ! , [ ] and dialogue dashes
  srt.py              subtitle files
web/
  app.py              FastAPI server
  static/index.html   UI
data/exceptions.json  the editable exception list (Punjabi and Hindi keys)
docs/rules/           punjabi.md, hindi.md: every rule, with examples
tests/                pytest suite (test_rules_punjabi.py, test_rules_hindi.py, ...)
tools/check_exceptions.py   compares the exception list with what the rules produce
```

## Use

```bash
pip install -r requirements.txt

python -m romanizer ਸਤਿ ਸ੍ਰੀ ਅਕਾਲ          # quick CLI (Punjabi or Hindi)
python -m pytest                            # tests
python tools/check_exceptions.py --show 50  # where rules and exceptions disagree
python -m uvicorn web.app:app --reload      # web UI at http://127.0.0.1:8000
```

```python
from romanizer import convert, convert_srt
convert("ਤੁਸੀਂ ਕਿਵੇਂ ਹੋ? ਮੈਂ ਠੀਕ ਹਾਂ।", capitalize=True)   # 'tusi kiven ho? Main thik han.'
convert("आप कैसे हैं?")                                 # 'aap kaise hain?'
convert(text, lang="hi")                                # only Hindi; "pa" = only Punjabi
```

Set `ADMIN_TOKEN` to require a token for uploading or clearing the exception list.

## Adding a language

Copy `romanizer/hindi/`, fill in `alphabet.py` for the new script, list its rules in `rules.py`
(reusing `common_rules.py` where they fit), and register it in `languages.py`.
