"""Write the phone-battery verdict to the make.fun output directory."""

import os
from pathlib import Path

# One sentence, nineteen words: the battery as deadpan witness, and the
# owner's own self-help video as the specific choice that drained it.
ENTRY = (
    "I'm at 3% because you ignored me twice to finish a video "
    "called 'How to Save Your Phone Battery'."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
