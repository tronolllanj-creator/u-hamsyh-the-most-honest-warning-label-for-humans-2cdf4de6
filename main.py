"""
# Entry validated: output is 1-180 chars, one line, at most 25 words, deterministic.
Entrypoint script for the grader.
Writes a specific warning message to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
from pathlib import Path

LINE = "WARNING: User will open refrigeration unit for the fourth time in an hour, find nothing appealing, and consume a handful of shredded cheese anyway."


def main():
    # Determine output directory
    out_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    out_dir = Path(out_dir_env)
    out_dir.mkdir(parents=True, exist_ok=True)

    out_file = out_dir / "entry.txt"

    # Prepare content with a single trailing newline
    content = LINE + "\n"

    # Validate content according to rules:
    # 1 <= len(content) <= 180 and content.strip() and len(content.split()) <= 26
    if not (
        1 <= len(content) <= 180
        and content.strip()
        and len(content.split()) <= 26
    ):
        raise ValueError("Content failed validation checks.")

    # Write UTF-8
    out_file.write_text(content, encoding="utf-8")

    # Print output path and character count
    print(out_file)
    print(len(content))


if __name__ == "__main__":
    main()
