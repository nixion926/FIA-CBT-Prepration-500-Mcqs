#!/usr/bin/env python3
"""Generate FIA CBT Test Preparation PDF with 500 MCQs."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from fpdf import FPDF

from questions import ALL_PARTS, TOTAL_QUESTIONS

OUTPUT_DIR = Path(__file__).parent / "output"
OUTPUT_PDF = OUTPUT_DIR / "FIA_CBT_500_MCQs.pdf"
ANSWER_KEY_PATH = OUTPUT_DIR / "answer_key.json"


def resolve_answer_key_from_json(path: Path | None = None) -> dict[str, str]:
    answer_path = path or ANSWER_KEY_PATH
    if answer_path.exists():
        with answer_path.open("r", encoding="utf-8") as handle:
            payload = json.load(handle)
            answers = payload.get("answers", {})
            if isinstance(answers, dict):
                return {str(k): str(v).upper() for k, v in answers.items()}
    return {}


class FIAPDF(FPDF):
    def __init__(self) -> None:
        super().__init__(format="A4", unit="mm")
        self.set_auto_page_break(auto=True, margin=20)
        self.set_margins(18, 18, 18)

    def effective_width(self) -> float:
        return self.w - self.l_margin - self.r_margin

    def safe_text(self, text: str) -> str:
        replacements = {
            "\u2013": "-",
            "\u2014": "-",
            "\u2018": "'",
            "\u2019": "'",
            "\u201c": '"',
            "\u201d": '"',
            "\u00b0": " degrees",
            "\u00d7": "x",
            "\u00f7": "/",
            "\u2192": "->",
        }
        for src, dst in replacements.items():
            text = text.replace(src, dst)
        return text.encode("latin-1", "replace").decode("latin-1")

    def write_line(self, text: str, h: float = 6, bold: bool = False) -> None:
        if self.get_y() > 265:
            self.add_page()
        self.set_x(self.l_margin)
        style = "B" if bold else ""
        self.set_font("Helvetica", style, 10)
        self.set_text_color(0, 0, 0)
        self.set_fill_color(255, 255, 255)
        self.multi_cell(self.effective_width(), h, self.safe_text(text))

    def write_option(self, label: str, text: str, is_correct: bool) -> None:
        if self.get_y() > 265:
            self.add_page()
        self.set_x(self.l_margin)
        if is_correct:
            self.set_fill_color(210, 245, 210)
            self.set_text_color(0, 110, 0)
            self.set_font("Helvetica", "B", 10)
            prefix = ">> "
        else:
            self.set_fill_color(255, 255, 255)
            self.set_text_color(0, 0, 0)
            self.set_font("Helvetica", "", 10)
            prefix = "   "
        self.multi_cell(
            self.effective_width(),
            5,
            self.safe_text(f"{prefix}({label.upper()}) {text}"),
            fill=is_correct,
        )
        self.set_text_color(0, 0, 0)
        self.set_fill_color(255, 255, 255)

    def footer(self) -> None:
        if self.page_no() > 1:
            self.set_y(-15)
            self.set_font("Helvetica", "I", 8)
            self.set_text_color(100, 100, 100)
            self.cell(0, 10, f"FIA CBT Preparation | Page {self.page_no()}", align="C")

    def add_cover(self) -> None:
        self.add_page()
        self.set_fill_color(15, 52, 96)
        self.rect(0, 0, 210, 297, style="F")
        self.set_y(70)
        self.set_font("Helvetica", "B", 32)
        self.set_text_color(255, 255, 255)
        self.multi_cell(0, 14, "FIA CBT TEST\nPREPARATION", align="C")
        self.ln(10)
        self.set_font("Helvetica", "", 18)
        self.multi_cell(0, 10, "500 Multiple Choice Questions\nComplete Practice Book", align="C")
        self.ln(20)
        self.set_font("Helvetica", "", 12)
        self.multi_cell(
            0,
            8,
            "Federal Investigation Agency (FIA)\nComputer Based Test (CBT)\n\n"
            "Parts: English | General Knowledge | Pakistan Affairs\n"
            "Islamic Studies & Science | Computer, Math, IQ & FIA\n\n"
            "Correct answers highlighted in green",
            align="C",
        )
        self.ln(30)
        self.set_font("Helvetica", "I", 11)
        self.cell(0, 10, "Edition 2026", align="C")

    def add_toc(self) -> None:
        self.add_page()
        self.set_text_color(0, 0, 0)
        self.set_font("Helvetica", "B", 20)
        self.cell(0, 12, "Table of Contents", ln=True)
        self.ln(6)
        entries = [
            ("Cover", 1),
            ("Table of Contents", 2),
        ]
        page = 3
        for part in ALL_PARTS:
            entries.append((part["title"], page))
            page += part["page_estimate"]
        entries.append(("Complete Answer Key", page))
        entries.append(("Index", page + 8))

        self.set_font("Helvetica", "", 11)
        for title, pg in entries:
            self.cell(150, 8, title)
            self.set_font("Helvetica", "", 11)
            self.cell(0, 8, str(pg), ln=True, align="R")

    def add_part_header(self, part_num: int, title: str, subtitle: str) -> None:
        self.add_page()
        self.set_fill_color(15, 52, 96)
        self.set_text_color(255, 255, 255)
        self.set_font("Helvetica", "B", 18)
        self.cell(0, 14, f"Part {part_num} - {title}", ln=True, fill=True)
        self.ln(2)
        self.set_font("Helvetica", "", 11)
        self.set_text_color(60, 60, 60)
        self.set_x(self.l_margin)
        self.multi_cell(
            self.effective_width(),
            7,
            self.safe_text(subtitle + "\n(Correct answers are highlighted in green.)"),
        )
        self.ln(4)

    def add_question(self, num: int, q: dict[str, Any], answer_key: dict[str, str]) -> None:
        self.set_text_color(0, 0, 0)
        self.write_line(f"Q{num}. {q['q']}", h=6, bold=True)

        correct_letter = answer_key.get(str(num))
        if correct_letter is None:
            correct_letter = q["ans"].upper()

        for label in ("a", "b", "c", "d"):
            self.write_option(label, q[label], label.upper() == correct_letter)
        self.ln(2)

    def add_answer_key(self, all_answers: list[tuple[int, str, str]]) -> None:
        self.add_page()
        self.set_font("Helvetica", "B", 20)
        self.cell(0, 12, "Complete Answer Key", ln=True)
        self.ln(4)
        self.set_font("Helvetica", "", 9)
        cols = 5
        col_w = 34
        rows_per_col = 20
        for block_start in range(0, len(all_answers), cols * rows_per_col):
            block = all_answers[block_start : block_start + cols * rows_per_col]
            if block_start > 0 and self.get_y() > 240:
                self.add_page()
            for row in range(rows_per_col):
                y = self.get_y()
                has_row = False
                for col in range(cols):
                    idx = row + col * rows_per_col
                    if idx < len(block):
                        item = block[idx]
                        x = 18 + col * col_w
                        self.set_xy(x, y)
                        if item[2] == q["ans"].upper() if False else True:
                            pass
                        self.set_fill_color(210, 245, 210)
                        self.set_text_color(0, 110, 0)
                        self.set_font("Helvetica", "B", 9)
                        self.cell(col_w, 5, f"Q{item[0]}: {item[2]}", fill=True)
                        self.set_text_color(0, 0, 0)
                        self.set_font("Helvetica", "", 9)
                        has_row = True
                if has_row:
                    self.ln(5)
                else:
                    break
            self.ln(3)

    def add_index(self, topics: list[tuple[str, int]]) -> None:
        self.add_page()
        self.set_font("Helvetica", "B", 20)
        self.cell(0, 12, "Index", ln=True)
        self.ln(4)
        self.set_font("Helvetica", "", 10)
        for topic, pg in topics:
            self.cell(140, 6, topic)
            self.cell(0, 6, str(pg), ln=True, align="R")


def build_pdf() -> Path:
    OUTPUT_DIR.mkdir(exist_ok=True)
    pdf = FIAPDF()
    pdf.add_cover()
    pdf.add_toc()

    answer_key = resolve_answer_key_from_json(ANSWER_KEY_PATH)
    all_answers: list[tuple[int, str, str]] = []
    index_topics: list[tuple[str, int]] = []
    current_page = 3

    for i, part in enumerate(ALL_PARTS, 1):
        pdf.add_part_header(i, part["short_title"], part["description"])
        index_topics.append((part["title"], current_page))
        start_num = part["start_num"]
        for j, q in enumerate(part["questions"]):
            num = start_num + j
            pdf.add_question(num, q, answer_key)
            correct_letter = answer_key.get(str(num), q["ans"].upper())
            all_answers.append((num, part["short_title"], correct_letter))
        current_page += part["page_estimate"]

    pdf.add_answer_key(all_answers)
    index_topics.extend(
        [
            ("Answer Key", current_page),
            ("Grammar & Vocabulary", 3),
            ("Synonyms & Antonyms", 5),
            ("World Geography", 23),
            ("Pakistan Constitution", 43),
            ("Current Affairs 2025-26", 53),
            ("Islamic History", 63),
            ("Everyday Science", 73),
            ("Computer Basics", 83),
            ("Mathematics", 88),
            ("IQ & Analytical Reasoning", 93),
            ("FIA Act & Functions", 98),
        ]
    )
    pdf.add_index(index_topics)

    pdf.output(str(OUTPUT_PDF))

    # Save JSON backup
    backup = {
        "total": TOTAL_QUESTIONS,
        "parts": [
            {"title": p["title"], "count": len(p["questions"])} for p in ALL_PARTS
        ],
        "answers": {str(a[0]): a[2] for a in all_answers},
    }
    (OUTPUT_DIR / "answer_key.json").write_text(json.dumps(backup, indent=2))

    return OUTPUT_PDF


if __name__ == "__main__":
    path = build_pdf()
    print(f"PDF generated: {path}")
    print(f"Total questions: {TOTAL_QUESTIONS}")
