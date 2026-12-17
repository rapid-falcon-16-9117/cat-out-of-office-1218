"""Cat's out-of-office auto-reply, written to the entry file."""

import os
from pathlib import Path

REPLY = (
    "Out of office: my human returns Monday, I have claimed the warm "
    "laptop and fired the vacuum, and urgent matters will be reviewed "
    "between naps three and four."
)


def main() -> None:
    assert len(REPLY) <= 200, f"reply is {len(REPLY)} chars, cap is 200"
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(REPLY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
