#!/usr/bin/env python3
"""First Wins, Numeric Sort — entry program. Writes the entry text to /output/entry.txt."""
import os
from pathlib import Path

ENTRY = '// JSON cleanup: keep the first record per id, sort by numeric id.\n// Read all of stdin (works as CommonJS or ESM, no imports needed).\nlet input = "";\nprocess.stdin.setEncoding("utf8");\nprocess.stdin.on("data", (chunk) => { input += chunk; });\nprocess.stdin.on("end", () => {\n  const records = JSON.parse(input);\n\n  // One pass: index the first record seen for each id; later\n  // duplicates (even with different data) are dropped.\n  const firstById = new Map();\n  for (const record of records) {\n    if (!firstById.has(record.id)) firstById.set(record.id, record);\n  }\n\n  // Numeric comparison (not subtraction or string order), so\n  // negatives and large safe integers sort correctly.\n  const cleaned = [...firstById.values()].sort((a, b) =>\n    a.id < b.id ? -1 : a.id > b.id ? 1 : 0\n  );\n\n  // Exactly the resulting JSON array, every field preserved.\n  process.stdout.write(JSON.stringify(cleaned));\n});\n'
MAX_CHARS = 1000

def main():
    assert ENTRY.strip() and len(ENTRY) <= MAX_CHARS
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters to {out}")

if __name__ == "__main__":
    main()
