"""FIA CBT 500 MCQ question bank."""

from .part1_english import QUESTIONS as ENGLISH
from .part2_gk import QUESTIONS as GK
from .part3_pakistan import QUESTIONS as PAKISTAN
from .part4_islamic_science import QUESTIONS as ISLAMIC_SCIENCE
from .part5_computer_math_iq_fia import QUESTIONS as COMPUTER_MATH

ALL_PARTS = [
    {
        "title": "Part 1 - English (100 MCQs)",
        "short_title": "English",
        "description": "Grammar, vocabulary, comprehension, synonyms, antonyms, prepositions, tenses, and sentence correction.",
        "start_num": 1,
        "page_estimate": 20,
        "questions": ENGLISH,
    },
    {
        "title": "Part 2 - General Knowledge (100 MCQs)",
        "short_title": "General Knowledge",
        "description": "World geography, history, international organizations, famous personalities, sports, and general awareness.",
        "start_num": 101,
        "page_estimate": 20,
        "questions": GK,
    },
    {
        "title": "Part 3 - Pakistan Affairs & Current Affairs (100 MCQs)",
        "short_title": "Pakistan Affairs",
        "description": "Pakistan history, constitution, geography, economy, and current affairs (2024-2026).",
        "start_num": 201,
        "page_estimate": 20,
        "questions": PAKISTAN,
    },
    {
        "title": "Part 4 - Islamic Studies & Everyday Science (100 MCQs)",
        "short_title": "Islamic Studies & Science",
        "description": "Islamic history, pillars of Islam, Quran & Hadith, prophets, and everyday/general science.",
        "start_num": 301,
        "page_estimate": 20,
        "questions": ISLAMIC_SCIENCE,
    },
    {
        "title": "Part 5 - Computer, Math, IQ & FIA (100 MCQs)",
        "short_title": "Computer, Math, IQ & FIA",
        "description": "Computer fundamentals, mathematics, analytical/IQ reasoning, and FIA-specific knowledge.",
        "start_num": 401,
        "page_estimate": 20,
        "questions": COMPUTER_MATH,
    },
]

TOTAL_QUESTIONS = sum(len(p["questions"]) for p in ALL_PARTS)
