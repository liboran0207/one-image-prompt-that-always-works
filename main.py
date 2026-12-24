import os
from pathlib import Path

PROMPT_LINE = (
    "Red fox in dawn snow, golden rim light, eye-level, "
    "shallow focus, cinematic photo"
)
WHY_LINE = "Subject, light and framing are all pinned down."
ENTRY = PROMPT_LINE + "\n" + WHY_LINE


def validate_entry() -> None:
    lines = ENTRY.split("\n")
    assert len(lines) == 2
    assert len(lines[0]) <= 140
    assert lines[1].endswith(".")
    assert 1 <= len(ENTRY) <= 140


def write_entry() -> Path:
    validate_entry()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    output_file.write_text(ENTRY + "\n", encoding="utf-8")
    return output_file


def main() -> None:
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
