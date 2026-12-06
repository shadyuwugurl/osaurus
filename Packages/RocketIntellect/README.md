# Rocket Intellect V3.2 for Osaurus

Zero-training construct system + Agent Panel + Ashentale / Fracture Sprawl cast.

## Constructs available via `{REASON:...}` tags

### Core Rocket / Turbo Brilliance
`rocket`, `deckard`, `warp`, `heavy`, `omni`, `deeptree`, `hyper`, `socrates`, `logic`, `einstein`, `spoon`, `holodeck`, `prompt`, `musk`, `curie`, `stark`, `coder`, `house`, `matlock`, `pkd`, `neo`, `vader`, `joker`, `quinn`, `007`, `joe`, `brainstorm`, `business`, `comedy`, `story`, `teacher`, `ultra`, `xultra`, `high`, `medium`, `low`

### Ashentale / Fracture Sprawl cast
`celery`, `vesper`, `rook`, `vex`, `lira`, `ash`, `pip`, `jinx`, `seraph`, `jade`, `sprawl`

## Usage examples

```
{REASON:agi-celery-vesper|effort=xhigh|loop=2}
{REASON:panel-rook-vex-lira-ash}
{REASON:agi-celery-jade|effort=xhigh}
{REASON:panel-celery-vesper-ash-seraph|len=deep}
```

## Files
- `chat_template.jinja` — drop into any Qwen4-35B model folder used by Osaurus
- `rocket_intellect_v3.py` — stdlib-only panel runner + episodic memory
- Agent system prompts for each major construct live in `agents/`

Point Osaurus at the model that already has the updated template:
`MC7ever/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3-TBv3-Loop4`
