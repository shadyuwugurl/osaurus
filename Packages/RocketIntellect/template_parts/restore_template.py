#!/usr/bin/env python3
"""Restore full chat_template.jinja from part files."""
from pathlib import Path
import base64, zlib, sys
here = Path(__file__).parent
parts = sorted(here.glob("chat_template.part*.b64"))
if not parts:
    print("No part files found", file=sys.stderr); sys.exit(1)
b64 = "".join(p.read_text().strip() for p in parts)
data = zlib.decompress(base64.b64decode(b64))
out = here / "chat_template.jinja"
out.write_bytes(data)
print(f"Wrote {out} ({len(data)} bytes)")
