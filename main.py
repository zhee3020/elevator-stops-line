import os
from pathlib import Path

ENTRY = "I stopped between 4 and 5 because the man from 5 presses my alarm button daily, then acts surprised when I finally answer it."


def validate(text):
    assert "\n" not in text
    assert 1 <= len(text) <= 160
    assert text == text.strip()
    return text


def main():
    validate(ENTRY)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
