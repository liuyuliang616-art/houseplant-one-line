"""Entry for make.fun bounty: One Line From a Houseplant That Has Given Up.

Writes the one-line entry to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output), UTF-8, one line. Falls back to ./output for local runs.
"""

import os

LINE = "Thanks for the bigger pot. I was running out of room to do nothing."


def candidate_dirs():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield env_dir
    yield "/output"
    yield os.path.join(os.getcwd(), "output")


def main() -> None:
    for directory in candidate_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            target = os.path.join(directory, "entry.txt")
            with open(target, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            print(f"wrote {target}")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
