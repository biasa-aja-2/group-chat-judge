"""Group chat name for the chat between me and the make.fun Judge AI.

Writes one funny group chat name to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Pure stdlib, deterministic: the same bytes every run.
"""

import os

ENTRY = "The Judge Is Typing... (I'm Already Guilty)"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts characters, and the text must
    # read cleanly as exactly one line.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
