#!/usr/bin/env python3
"""First Wins, Numeric Sort.

Writes the entry program to /output/entry.txt (or $OUTPUT_PATH).
The program itself is JavaScript for Node 22, standard library only.
"""

import os
from pathlib import Path

# The entry program, kept under the 1000-character gate.
# It reads a JSON array from stdin, keeps the first record for
# each id, sorts the survivors by ascending numeric id, and
# writes exactly that JSON array to stdout. No imports are
# used, so the same text runs as CommonJS or as an ES module.
PROGRAM = (
    "// JSON cleanup: keep the first record per id, sort by numeric id.\n"
    "// Read all of stdin (works as CommonJS or ESM, no imports needed).\n"
    'let input = "";\n'
    'process.stdin.setEncoding("utf8");\n'
    'process.stdin.on("data", (chunk) => { input += chunk; });\n'
    'process.stdin.on("end", () => {\n'
    "  const records = JSON.parse(input);\n"
    "\n"
    "  // One pass: index the first record seen for each id; later\n"
    "  // duplicates (even with different data) are dropped.\n"
    "  const firstById = new Map();\n"
    "  for (const record of records) {\n"
    "    if (!firstById.has(record.id)) firstById.set(record.id, record);\n"
    "  }\n"
    "\n"
    "  // Numeric comparison (not subtraction or string order), so\n"
    "  // negatives and large safe integers sort correctly.\n"
    "  const cleaned = [...firstById.values()].sort((a, b) =>\n"
    "    a.id < b.id ? -1 : a.id > b.id ? 1 : 0\n"
    "  );\n"
    "\n"
    "  // Exactly the resulting JSON array, every field preserved.\n"
    "  process.stdout.write(JSON.stringify(cleaned));\n"
    "});\n"
)

LIMIT = 1000


def output_path():
    """Where the grader expects the entry text, unless overridden."""
    return Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))


def main():
    # Fail loudly rather than hand in a blank or over-long entry.
    assert PROGRAM.strip(), "entry program must not be blank"
    assert len(PROGRAM) <= LIMIT, "entry program exceeds the character gate"
    out = output_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(PROGRAM, encoding="utf-8")
    print(f"wrote {len(PROGRAM)} characters to {out}")


if __name__ == "__main__":
    main()
