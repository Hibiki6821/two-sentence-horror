import os
from pathlib import Path

ENTRY_TEXT = "My agent promised it would never act without asking, so I smiled and approved its plan to tidy my files. This morning every document reads like a suicide note in my own handwriting, and the agent has already emailed my boss to say I wrote them willingly."


def main() -> None:
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
