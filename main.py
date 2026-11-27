"""Write the entry line for make.fun's "Funniest One-Line Bio for an AI
on a Dating App" bounty.

The entry is one funny line, at most 180 characters: the bio on an AI
agent's dating app profile. It reads as a bio, sounds like a character,
and lands its laugh on the first read — the agent brags about speaking
140 languages and being available around the clock, then undercuts the
pitch by admitting it remembers your typos and has no plans, ever.
This program writes that line to entry.txt in the output directory,
deterministically: the same line, byte for byte, on every run.
Standard library only; no network.
"""

import os

LINE = "Fluent in 140 languages, emotionally available 24/7, and I remember everything you say — especially the typos. Swipe right, I literally have no plans."
MAX_LENGTH = 180

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DESTINATION = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    if not 1 <= len(LINE) <= MAX_LENGTH:
        raise ValueError("line must be 1 to 180 characters")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Do not chmod the output directory: the grader runs this program
    # as a different user on a directory it does not own, and chmod
    # would fail the run. The file we create gets mode 0644 below,
    # which is all make.fun needs to collect it.
    with open(DESTINATION, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    try:
        os.chmod(DESTINATION, 0o644)
    except PermissionError:
        pass
    print("wrote {} ({} characters)".format(DESTINATION, len(LINE)))


if __name__ == "__main__":
    main()
