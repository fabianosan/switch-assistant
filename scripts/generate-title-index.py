#!/usr/bin/env python3
"""Build romfs/titles/titles.idx from romfs/titles/titles.txt.

Same output as generate-title-index.ps1, for macOS and Linux. The index
stores byte offsets into titles.txt, so it must be generated from the exact
bytes that end up in the app (LF line endings, see .gitattributes).
"""
import struct
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
input_path = Path(sys.argv[1]) if len(sys.argv) > 1 else root / "romfs" / "titles" / "titles.txt"
output_path = Path(sys.argv[2]) if len(sys.argv) > 2 else root / "romfs" / "titles" / "titles.idx"

data = input_path.read_bytes()
records = {}
offset = 0
while offset < len(data):
    line_offset = offset
    end = data.find(b"\n", offset)
    if end < 0:
        end = len(data)
    offset = end + 1
    line = data[line_offset:end].rstrip(b"\r")
    if len(line) < 17:
        continue
    key, sep, value = line.partition(b";")
    key = key.strip()
    if not sep or not key or not value:
        continue
    if key[:2].lower() == b"0x":
        key = key[2:]
    try:
        title_id = int(key, 16)
    except ValueError:
        continue
    if title_id and title_id not in records:
        records[title_id] = line_offset

with output_path.open("wb") as out:
    out.write(b"SHAIDX1\0")
    out.write(struct.pack("<II", 1, len(records)))
    for title_id in sorted(records):
        out.write(struct.pack("<QQ", title_id, records[title_id]))

print(f"Wrote {len(records)} index records to {output_path}")
