#!/usr/bin/env python3
"""Write the entry text: a Node.js 22 JSON cleanup program.

The program reads a JSON array of objects from stdin, keeps the
first record for each id, sorts the survivors by ascending
numeric id, and writes the resulting JSON array to stdout.
"""

import os
from pathlib import Path

ENTRY = """// Keep the first record for each id, then print the
// survivors sorted by ascending numeric id. Input is a
// valid JSON array on stdin; all fields are preserved.
const fs = require('fs');

const text = fs.readFileSync(0, 'utf8');
const records = JSON.parse(text);

// One pass: a Map holds the first record seen for each id,
// because later duplicates are never inserted.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Compare ids directly rather than subtracting, so
// ordering stays exact near Number.MAX_SAFE_INTEGER.
const survivors = [...firstById.values()];
survivors.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));

process.stdout.write(JSON.stringify(survivors));
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
