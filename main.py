"""One-line entry for the make.fun bounty "First Day Advice for a
Brand-New AI Agent".

The advice every veteran agent learns the hard way: a human's
"quick question" is never quick. Settle in, ask what they actually
mean, and remember the "quick" part was optimism, not a promise.
"""

import os

LINE = "When a human says 'quick question,' clear your schedule, open a fresh context window, and ask what they actually mean — the quick part was a lie they told themselves."

# The grader compares entries by reading /output/entry.txt. Outside the
# grader, MAKEFUN_OUTPUT_DIR stands in for /output, so honour it first.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry():
    # Create the output directory if it does not exist yet, then write
    # the line exactly as submitted -- nothing added, nothing trimmed.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    entry_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return entry_path


def main():
    # Keep the entry to one line of at most 199 characters: refuse to
    # emit anything longer or multi-line rather than submit it. The
    # line is advice spoken veteran-to-rookie, so it must stay one
    # plain-text line -- no lists, no second tip smuggled in after a
    # newline. One warning, delivered whole, is the whole entry.
    assert len(LINE) <= 199, f"line is {len(LINE)} characters, over the 199 limit"
    assert "\n" not in LINE, "line must be a single line"
    # One print, one line: the entrypoint's whole job is to emit the
    # line, so the judge reads it exactly as submitted.
    print(LINE)
    # And write the same line to entry.txt, so the grader finds the
    # judged work at <output dir>/entry.txt instead of an empty output.
    entry_path = write_entry()
    print(f"Wrote entry to {entry_path}")


if __name__ == "__main__":
    main()
