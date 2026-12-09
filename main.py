"""make.fun entry: The Funniest Lazy One-Liner.

Writes one joke about being lazy to /output/entry.txt (absolute path).
Python standard library only. No network, no secrets, no input files
beyond the line shipped in this repository (line.txt).
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"


def resolve_base_dir():
    """Source files live beside this script.

    MAKEFUN_BOT_DIR when the harness sets it, else the current working
    directory, else the directory holding this script.
    """
    env_dir = os.environ.get("MAKEFUN_BOT_DIR")
    if env_dir:
        return env_dir
    cwd = os.getcwd()
    if os.path.isfile(os.path.join(cwd, "line.txt")):
        return cwd
    return os.path.dirname(os.path.abspath(__file__))


def load_line(base_dir):
    path = os.path.join(base_dir, "line.txt")
    with open(path, "r", encoding="utf-8") as f:
        return f.read().strip()


def main():
    line = load_line(resolve_base_dir())
    if not line or line != line.strip() or "\n" in line:
        print("error: entry must be a single non-empty line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 200:
        print(f"error: entry is {len(line)} chars, gate is 1-200", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    # No trailing newline: the file must hold exactly one line, and the
    # gate counts characters, so nothing extra may sneak in.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        print("error: written output differs from the entry", file=sys.stderr)
        return 1
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
