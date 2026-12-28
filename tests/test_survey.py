import csv
import hashlib
import importlib.util
import json
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/survey-writer"
spec = importlib.util.spec_from_file_location("survey", SKILL / "scripts/survey.py")
s = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s)


class SurveyTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "主题 survey"
        self.args = Namespace(path=self.root, topic="训练 & 20%", title_en="Test A_B", lang="both")
        s.new(self.args)

    def append(self, name, *vals):
        with (self.root / (name + ".csv")).open("a", encoding="utf8", newline="") as f:
            csv.writer(f).writerow(vals)

    def ready(self):
        self.append("search", "2026-01-01", "fixture", "A,B", "demo")
        for key in "ab":
            self.append("works", key, key, "https://example.org", "v1", "include", "demo")
        self.append("claims", "C1", "inference", "a|b", "table 1", "pair", "demo", "example")
        (self.root / "library.bib").write_text("@misc{a,title={A}}\n@misc{b,title={B}}", encoding="utf8")
        for lang in ("en", "zh"):
            (self.root / (lang + ".tex")).write_text(r"\cite{a,b}\label{foo}\ref{foo}%\cite{fake}", encoding="utf8")

    def test_draft(self):
        s.check(self.root, False)
        with self.assertRaises(ValueError):
            s.check(self.root, True)
        with self.assertRaises(FileExistsError):
            s.new(self.args)

    def test_ready(self):
        self.ready()
        s.check(self.root, True)

    def test_unknown_citation(self):
        self.ready()
        (self.root / "zh.tex").write_text(r"\cite{z}", encoding="utf8")
        with self.assertRaisesRegex(ValueError, "missing bibliography"):
            s.check(self.root, True)

    def test_label_drift(self):
        self.ready()
        (self.root / "en.tex").write_text(r"\citep{a,b}\label{diff}", encoding="utf8")
        with self.assertRaisesRegex(ValueError, "labels differ"):
            s.check(self.root, True)

    def test_wrong_source(self):
        self.ready()
        self.append("claims", "C2", "reported", "x", "p3", "pair", "x", "y")
        with self.assertRaisesRegex(ValueError, "Unknown evidence"):
            s.check(self.root, True)

    def test_timeline(self):
        self.ready()
        for k, month in zip("ab", ["01", "02"]):
            self.append("nodes", k, "demo", "2025-" + month, "src", "team", "page 1", "")
        self.append("edges", "a", "b", "method", "reuse", "p2", "url")
        s.check(self.root, True)
        self.append("edges", "b", "a", "idea", "reuse", "p1", "url")
        with self.assertRaisesRegex(ValueError, "Reverse chronology"):
            s.check(self.root, True)

    def test_packet(self):
        p = self.root / "en.tex"
        dst = self.root.parent / "packet"
        s.freeze(dst, [p])
        self.assertEqual({x.name for x in dst.iterdir()}, {"en.tex", "sha256.json"})
        self.assertEqual(json.loads(s.read(dst / "sha256.json"))["en.tex"], hashlib.sha256(p.read_bytes()).hexdigest())
        with self.assertRaises(FileExistsError):
            s.freeze(dst, [p])
        with self.assertRaises(ValueError):
            s.freeze(dst.parent / "duplicate", [p, p])


if __name__ == "__main__":
    unittest.main()
