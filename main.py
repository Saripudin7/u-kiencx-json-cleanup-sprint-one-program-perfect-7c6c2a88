#!/usr/bin/env python3
"""JSON Cleanup Sprint — writes the Node.js 22 solution source to entry.txt.

The entry text is the JavaScript program itself: it reads a JSON array of
records from stdin, keeps the first record per id (a Map never overwrites an
existing key here because of the has() guard), sorts survivors by ascending
numeric id (subtraction handles negatives numerically), and writes the array
to stdout with every field preserved by JSON.parse/JSON.stringify.

SPDX-License-Identifier: MIT
"""

import os
import sys

PROGRAM = """// JSON cleanup: first record per id wins, sorted by ascending numeric id.
let data = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => { data += chunk; });
process.stdin.on("end", () => {
  const firstById = new Map();
  for (const record of JSON.parse(data)) {
    if (!firstById.has(record.id)) firstById.set(record.id, record);
  }
  // Numeric subtraction: -10 sorts before -2, exactly as required.
  const cleaned = [...firstById.values()].sort((a, b) => a.id - b.id);
  process.stdout.write(JSON.stringify(cleaned) + "\\n");
});
"""

# Gate guard: UTF-8 text of 1-1000 characters.
assert 1 <= len(PROGRAM) <= 1000, "program must be 1-1000 characters"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PROGRAM)
    return 0


if __name__ == "__main__":
    sys.exit(main())
