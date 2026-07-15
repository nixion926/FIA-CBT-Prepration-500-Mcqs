# FIA CBT Test Preparation — 500 MCQs

Complete practice book for the **Federal Investigation Agency (FIA) Computer Based Test (CBT)**.

## Structure

```
├── Cover
├── Table of Contents
├── Part 1 – English (100 MCQs)
├── Part 2 – General Knowledge (100 MCQs)
├── Part 3 – Pakistan Affairs & Current Affairs (100 MCQs)
├── Part 4 – Islamic Studies & Everyday Science (100 MCQs)
├── Part 5 – Computer, Math, IQ & FIA (100 MCQs)
├── Complete Answer Key
└── Index
```

## Output

- **PDF:** `output/FIA_CBT_500_MCQs.pdf` (74 pages)
- **Answer key (JSON):** `output/answer_key.json`

## Regenerate

```bash
python3 -m venv .venv
.venv/bin/pip install fpdf2
.venv/bin/python questions/generator.py   # rebuild question modules
.venv/bin/python generate_pdf.py          # build PDF
```

## Topics Covered

| Part | Topics |
|------|--------|
| 1 | Grammar, tenses, synonyms, antonyms, idioms, spelling |
| 2 | World geography, history, UN/organizations, science basics |
| 3 | Pakistan history, constitution, geography, current affairs |
| 4 | Islamic studies, Quran/Hadith, everyday science |
| 5 | Computer basics, math, IQ/analytical reasoning, FIA-specific |
