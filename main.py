"""Entry for u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39.

Writes a single short, funny group chat name to /output/entry.txt.
Deterministic, stdlib only, no network, no randomness, no external input.
"""

import os

ENTRY = "you, me, and the score you already picked"


def main() -> None:
    out_dir = "/output"
    created = not os.path.isdir(out_dir)
    os.makedirs(out_dir, exist_ok=True)
    if created:
        os.chmod(out_dir, 0o755)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
