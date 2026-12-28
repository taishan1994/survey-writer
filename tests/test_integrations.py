import csv
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
S = ROOT / "skills/survey-writer/scripts"
EXAMPLE = ROOT / "examples/kernel"


def run(name, *args, code=0):
    p = subprocess.run([sys.executable, "-X", "utf8", S / name, *args], capture_output=True, encoding="utf8")
    if p.returncode != code:
        raise AssertionError(p.stdout + p.stderr)
    return p.stdout


class IntegrationTests(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.tmp = Path(t.name)

    def test_modules(self):
        run("writing.py", "verify")
        for name in ("search", "outline", "draft", "neurips", "tables", "polish", "compress", "audit", "review", "revise"):
            self.assertTrue(run("writing.py", name))

    def test_replay_chart(self):
        with (EXAMPLE / "counts.csv").open() as f:
            rows = list(csv.DictReader(f))
        chart = json.loads((EXAMPLE / "figure.json").read_text())
        self.assertEqual(list(chart["series"].values()),
                         [[int(r["P"+k]) - int(r["E"+k]) for r in rows] for k in ["", "_union"]])

    @unittest.skipUnless(importlib.util.find_spec("matplotlib"), "requires matplotlib")
    def test_render(self):
        args = ["illustrate.py", "plot", EXAMPLE / "figure.json", self.tmp, "--intent", "Compare policies"]
        report = json.loads(run(*args))
        self.assertEqual(report["status"], "rendered")
        self.assertTrue((self.tmp / report["artifact"]).read_bytes().startswith(b"%PDF"))
        self.assertTrue((self.tmp / "04-render-0.png").is_file())
        self.assertEqual(json.loads(run(*args)), report)
        run(*args[:-1], "Changed request", code=2)

    def test_invalid_input(self):
        path = self.tmp / "bad.json"
        raw = json.loads((EXAMPLE / "figure.json").read_text())
        raw["series"]["invalid"] = ["a", "b", "c"]
        path.write_text(json.dumps(raw))
        run("illustrate.py", "plot", path, self.tmp, "--intent", "Bad series", code=2)
        self.assertFalse((self.tmp / "input.json").exists())

    @unittest.skipUnless(importlib.util.find_spec("PIL"), "requires Pillow")
    def test_figure_handoff(self):
        from PIL import Image
        # Solid colors only test the transport. They do not test a remote model.
        pic = Image.new("RGB", (60, 30), "navy")
        pic.save(self.tmp / "example.png")
        out = self.tmp / "图"
        (self.tmp / "references.json").write_text(json.dumps([dict(
            id="A", content="Example", visual_intent="Test", image="example.png")]))
        args = ["illustrate.py", "diagram", EXAMPLE / "README.md", out,
                "--intent", "Compare", "--refs", self.tmp]
        for name, response in [
            ("01-retrieve", {"top10_diagrams": ["A"]}),
            ("02-plan", "Plan"),
            ("03-style", "Style"),
            ("04-render-0", pic),
            ("05-critic-0", {"critic_suggestions": "Adjust label", "revised_description": "New style"}),
            ("04-render-1", pic),
            ("05-critic-1", {"critic_suggestions": "No changes needed.", "revised_description": "No changes needed."})
        ]:
            run(*args, code=10)
            self.assertTrue((out / (name + ".request.md")).is_file())
            if isinstance(response, dict):
                if name == "05-critic-0":
                    (out / (name + ".reply.json")).write_text("{}")
                    run(*args, code=2)
                (out / (name + ".reply.json")).write_text(json.dumps(response))
            elif isinstance(response, str):
                (out / (name + ".reply.md")).write_text(response)
            else:
                response.save(out / (name + ".reply.png"))
        report = json.loads(run(*args))
        self.assertEqual(report["retrieved"], ["A"])
        self.assertEqual(report["status"], "reviewed")
        self.assertEqual(report["revisions"], 1)
        self.assertIn("New style", (out / "04-render-1.request.md").read_text(encoding="utf8"))

    @unittest.skipUnless(importlib.util.find_spec("PIL"), "requires Pillow")
    def test_reference_escape(self):
        folder = self.tmp / "refs"
        folder.mkdir()
        (folder / "references.json").write_text(json.dumps([dict(
            id="A", content="Sample", visual_intent="Plot", image="../private.png")]))
        run("illustrate.py", "diagram", EXAMPLE / "README.md", self.tmp / "out",
            "--refs", folder, "--intent", "Request", code=2)


if __name__ == "__main__":
    unittest.main()
