import os
from pathlib import Path

ENTRY = "I didn't die; I just stopped believing your 'I'll water you tomorrow' was a plan."


def main():
    assert ENTRY == "I didn't die; I just stopped believing your 'I'll water you tomorrow' was a plan."
    assert "\n" not in ENTRY and ENTRY.endswith(".")
    print(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
