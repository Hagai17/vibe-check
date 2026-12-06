"""Vibe Check entry.

A program that writes one sentence naming the vibe of its own codebase
to /output/entry.txt. The codebase is this repo: one file whose whole job
is producing that single sentence.
"""

LINE = (
    "Vibe: a repo that downloaded an eight-megabyte kit, "
    "read eighty kilobytes of rules, and now has exactly "
    "one sentence to show for it."
)


def main() -> None:
    # Self-check the gate before writing: 1 to 199 characters, not blank.
    if not 1 <= len(LINE) <= 199 or not LINE.strip():
        raise SystemExit("entry line fails the 1-199 character gate")
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        import os

        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
