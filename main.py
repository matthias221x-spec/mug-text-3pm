"""Empty coffee mug text entry for make.fun.

Writes one text message (160 characters or fewer) from an empty mug
at 3 PM to entry.txt in the output directory.
"""
import os
from pathlib import Path

LINE = (
    "u up? It's 3 PM, it's me, your mug — empty since noon and "
    "exactly one refill away from forgiving you."
)
MAX_CHARS = 160


def main() -> int:
    assert 1 <= len(LINE) <= MAX_CHARS
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
