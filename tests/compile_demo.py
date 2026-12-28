"""Smoke-test both languages in an isolated workspace, with optional local style."""
import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--style", type=Path)
args = parser.parse_args()
script = Path(__file__).resolve().parents[1] / "skills/survey-writer/scripts/survey.py"
with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp) / "survey"
    subprocess.run([sys.executable, str(script), "new", str(root), "--topic", "推理缓存与服务",
                    "--title-en", "Caching for inference"], check=True)
    if args.style:
        shutil.copyfile(args.style, root / "neurips_2026.sty")
        for dependency in ("environ.sty", "trimspaces.sty"):
            source = args.style.with_name(dependency)
            if source.is_file():
                shutil.copyfile(source, root / dependency)
    (root / "library.bib").write_text("@misc{demo,author={Test, A.},title={Fixture},year={2025}}\n", encoding="utf8")
    for lang in ("zh", "en"):
        tex = root / (lang + ".tex")
        tex.write_text(tex.read_text(encoding="utf8").replace("% DRAFT: write abstract", r"Example~\cite{demo}.")
                       .replace("% DRAFT: develop argument", "Example."), encoding="utf8")
        cmd = ["xelatex", "-no-shell-escape", "-interaction=nonstopmode", "-halt-on-error", tex.name]
        for step in (cmd, ["bibtex", lang], cmd, cmd):
            result = subprocess.run(step, cwd=root, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            if result.returncode:
                raise SystemExit(result.stdout.decode("utf8", errors="replace")[-1600:])
        log = (root / (lang + ".log")).read_text(encoding="utf8", errors="replace")
        if args.style and "neurips_2026.sty" not in log:
            raise SystemExit("Expected a local NeurIPS style")
        bad = [l for l in log.splitlines() if any(x in l for x in ("undefined", "Overfull", "Missing character", "multiply defined"))]
        if bad or not (root / (lang + ".pdf")).is_file():
            raise SystemExit(str(bad))
        try:
            import pymupdf
        except ImportError:
            print("Install pymupdf to check headings in rendered PDFs")
        else:
            with pymupdf.open(root / (lang + ".pdf")) as pdf:
                words = "".join("".join(page.get_text() for page in pdf).split())
                for title in (("摘要", "参考文献") if lang == "zh" else ("Abstract", "References")):
                    if title not in words:
                        raise SystemExit(f"{lang}: missing {title} in {words[:200]}")
        print(lang, "OK", "NeurIPS" if args.style else "default")
