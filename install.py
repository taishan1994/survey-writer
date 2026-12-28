"""Install the skill locally, preserving any previous copy as a backup."""
import argparse
import hashlib
import os
import shutil
import tempfile
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "skills" / "survey-writer"


def files(folder):
    return {p.relative_to(folder): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in folder.rglob("*") if p.is_file() and "__pycache__" not in p.parts}


def install(home, update):
    home = home.expanduser().resolve()
    skills = home / "skills"
    dest = skills / SOURCE.name
    if dest.is_symlink() or (dest.exists() and not dest.is_dir()):
        raise SystemExit("Existing link or regular file. Choose another Codex home.")
    if SOURCE == dest.resolve() or SOURCE in dest.resolve().parents or dest.resolve() in SOURCE.parents:
        raise SystemExit("Choose a Codex home outside the skill source.")
    if dest.exists():
        if files(dest) == files(SOURCE):
            print("Already installed:", dest)
            return
        if not update:
            raise SystemExit("Local skill differs. Use --update to keep a backup and install this version.")
    skills.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=home) as temp:
        stage = Path(temp) / SOURCE.name
        shutil.copytree(SOURCE, stage, ignore=shutil.ignore_patterns("__pycache__"))
        if files(stage) != files(SOURCE):
            raise SystemExit("Incomplete copy")
        backup = None
        if dest.exists():
            backups = home / "skill-backups"
            backups.mkdir(exist_ok=True)
            backup = Path(tempfile.mkdtemp(dir=backups, prefix=SOURCE.name + "-")) / SOURCE.name
            dest.rename(backup)
            print("Previous copy:", backup)
        try:
            stage.rename(dest)
        except OSError:
            if backup and not dest.exists():
                backup.rename(dest)
            raise
    print("Installed:", dest)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--home", type=Path, default=Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex"))
    ap.add_argument("--update", action="store_true")
    args = ap.parse_args()
    install(args.home, args.update)
