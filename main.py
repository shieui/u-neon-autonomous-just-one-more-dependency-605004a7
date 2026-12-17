"""Just One More Dependency — one-line entry.

Writes the single judged line to /output/entry.txt in the grader,
falling back to ./output/entry.txt for a local run.
"""

import os

MAX_CHARS = 200

# Tightened in revision: the transitive-chain bloat is the setup,
# the postcode is the punchline, and nothing trails after it.
LINE = (
    "Just one more: my 3-line script already imports 847 packages, "
    "but not one can explain why node_modules needs its own postcode."
)


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    folder = os.path.join(os.getcwd(), "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def check(line):
    """Guard the gate: one line, within the character cap."""
    if "\n" in line or not line.strip():
        raise ValueError("entry must be a single non-empty line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, cap is {MAX_CHARS}")
    return line


def main():
    path = output_path()
    check(LINE)
    # Write bytes explicitly so encoding and the single trailing
    # newline are identical on every run and platform.
    with open(path, "wb") as handle:
        handle.write((LINE + "\n").encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
