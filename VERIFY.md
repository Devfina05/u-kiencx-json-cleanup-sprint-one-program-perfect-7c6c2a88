# Verify

Run `python3 -P -s main.py`; it writes the 909-character entry
deterministically to `/output/entry.txt` (or `$OUTPUT_PATH`).
Checked as both CommonJS and ESM: first record per id wins,
negatives and large safe integers sort numerically, empty
input stays `[]`, and stdout is exactly the JSON array.
main.py sha256: `5451a9ebdbfe8b87129f4522b160a2be56e47e35ca10f461b860d229535ac4d7`
