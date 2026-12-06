#!/usr/bin/env python3
"""Merge DavidAU Turbo Brilliance V2 chat_template with Rocket V3 additive layer.
Does NOT rewrite the original — only appends modes, system prompts, and map keys.

Usage:
  python merge_tb_v3.py chat_template-17.jinja -o chat_template.jinja
"""
from __future__ import annotations
import argparse
from pathlib import Path

NEW_MODS = [
    "celery", "vesper", "rook", "vex", "lira", "ash", "pip", "jinx", "seraph", "jade", "sprawl",
    "heavy", "rocket", "panel",
    "gta", "maxpayne", "cyberpunk", "redrising", "commonwealth", "skulduggery", "fractalverse",
    "minecraft", "terraria", "resevil", "warhammer", "marvel", "dc", "pragmata", "mgs",
    "fallout", "troopers", "dune", "starwars", "startrek", "potter", "dnd", "halflife",
    "shadowhunters", "supernatural", "blade", "bladerunner", "matrix", "gears", "madmax",
    "indy", "lotr", "trepang", "bond",
    "femboy", "tomboy", "intersex", "herm", "transvestite", "taboo_faith", "puppy", "kitten",
    "vampire", "angel", "lycan", "succubus", "chrome", "carving", "dragon", "mythic",
    "xheavy", "xrocket", "xcyberpunk", "xdune", "xhouse",
    "agi-vesper-rook", "agi-celery-vesper", "agi-cyberpunk-deckard", "agi-rocket-heavy",
]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source", type=Path, help="Original DavidAU chat_template.jinja")
    ap.add_argument("-o", "--out", type=Path, default=Path("chat_template.jinja"))
    ap.add_argument("--addons", type=Path, default=Path("turbo_v3_addons_block.txt"))
    ap.add_argument("--map-entries", type=Path, default=Path("turbo_v3_map_entries.txt"))
    args = ap.parse_args()
    src = args.source.read_text()
    addons = args.addons.read_text()
    map_entries = args.map_entries.read_text().rstrip() + "\n"

    rm_end = src.find("] %}", src.find("{%- set reason_mods = ["))
    if rm_end < 0:
        raise SystemExit("reason_mods not found")
    extra = "," + ",".join(f"'{m}'" for m in NEW_MODS)
    src = src[:rm_end] + extra + src[rm_end:]

    imap = src.find("{%- set instruction_map = {")
    if imap < 0:
        raise SystemExit("instruction_map not found")
    src = src[:imap] + "\n" + addons + "\n" + src[imap:]

    pos = src.find("'agi-stark-musk-coder'")
    if pos < 0:
        raise SystemExit("agi-stark-musk-coder not found")
    line_end = src.find("\n", pos)
    src = src[:line_end] + "\n" + map_entries + src[line_end:]

    header = "{#- ADDITIVE: Rocket Intellect V3 + Ashentale + Franchise + ERP. Original Turbo Brilliance V2 preserved. -#}\n"
    args.out.write_text(header + src)
    print(f"wrote {args.out} ({args.out.stat().st_size} bytes)")

if __name__ == "__main__":
    main()
