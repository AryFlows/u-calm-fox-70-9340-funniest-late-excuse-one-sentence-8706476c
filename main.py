import os
from pathlib import Path

SENTENCE = "Sorry I'm late, but I stopped to help a stranger move a piano, and it turned out we were moving it into my own apartment, which I don't remember buying."

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
