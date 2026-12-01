"""The Useless Invention Pitch Tank — make.fun entry (v3 revision).

Writes one pitch line (a string literal) to the entry file.
Default output path is /output/entry.txt (the grader provides it);
set the ENTRY_OUTPUT env var to redirect it (used for local testing).
Deterministic: every run writes the exact same bytes.
"""
import os

ENTRY = (
    "The IronFree steamer removes wrinkles in 9 seconds flat, Sharks "
    "\u2014 by removing the shirt. 400 shirts steamed, 0 wrinkles, "
    "0 shirts left."
)


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
