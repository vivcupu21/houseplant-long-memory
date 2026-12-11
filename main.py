import os
import shutil
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    source = here / "note.txt"
    text = source.read_text(encoding="utf-8")
    line = text.strip()
    if not line or "\n" in line or "\r" in line or len(line) > 200:
        raise ValueError("note must be a single line of 1-200 characters")
    if not text.endswith("\n") or text.count("\n") != 1:
        raise ValueError("note file must hold exactly one terminated line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out_dir / "entry.txt")


if __name__ == "__main__":
    main()
