import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from generate_pdf import resolve_answer_key_from_json


class AnswerKeyResolutionTests(unittest.TestCase):
    def test_uses_json_answer_key_when_available(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "answer_key.json"
            path.write_text(json.dumps({"answers": {"1": "B", "2": "C"}}))

            answers = resolve_answer_key_from_json(path)

            self.assertEqual(answers["1"], "B")
            self.assertEqual(answers["2"], "C")

    def test_falls_back_to_question_answers_when_json_missing(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "answer_key.json"
            path.write_text(json.dumps({"answers": {"1": "B"}}))

            answers = resolve_answer_key_from_json(path)

            self.assertEqual(answers["1"], "B")
            self.assertNotIn("2", answers)
