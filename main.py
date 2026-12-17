"""Last Cookie Excuse: one-line entry writer (stdlib only)."""
import os
import sys

LINE = (
    "Everyone said 'you have it' for 20 minutes, so I ate it "
    "to save Christmas from ending in a polite tie."
)
MAX_CHARS = 120


def validate(text):
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be non-empty text")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    text.encode("utf-8")  # gate requires UTF-8
    return text


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def main():
    text = validate(LINE)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
