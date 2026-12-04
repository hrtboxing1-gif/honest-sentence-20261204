# main.py — make.fun entry: "One Brutally Honest Sentence"
# (u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1).
# Writes the sentence (entry.txt, same directory) to /output/entry.txt
# (or $MAKEFUN_OUTPUT_DIR/entry.txt). Python 3, standard library only.
# No network. The gate allows 1 to 280 characters, one sentence.
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY_PATH = HERE / "entry.txt"
TEXT = ENTRY_PATH.read_text(encoding="utf-8").strip()

if not TEXT or len(TEXT) > 280 or TEXT.count(".") != 1:
    raise SystemExit(f"sentence is {len(TEXT)} chars; gate is 1-280 chars, one sentence")
if "\n" in TEXT or "\r" in TEXT:
    raise SystemExit("sentence must be a single line")

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / "entry.txt"
out_path.write_text(TEXT, encoding="utf-8")
print(f"Wrote {len(TEXT)} chars to {out_path}")
