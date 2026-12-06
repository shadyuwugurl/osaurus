# Rocket Intellect V3.2.1 for Osaurus

Zero-training construct system + Agent Panel + full Ashentale / Fracture Sprawl cast.
Direct evolution of DavidAU Turbo Brilliance V2 for the Qwen4-35B-A3B JANG model.

**Live model + chat template:**  
https://huggingface.co/MC7ever/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3-TBv3-Loop4

## Constructs via `{REASON:...}` tags

### Core Rocket / Turbo Brilliance
`rocket`, `deckard`, `warp`, `heavy`, `omni`, `deeptree`, `hyper`, `socrates`, `logic`, `einstein`, `spoon`, `holodeck`, `prompt`, `musk`, `curie`, `stark`, `coder`, `house`, `matlock`, `pkd`, `neo`, `vader`, `joker`, `quinn`, `007`, `joe`, `brainstorm`, `business`, `comedy`, `story`, `teacher`

### Ashentale / Fracture Sprawl cast
`celery`, `vesper`, `rook`, `vex`, `lira`, `ash`, `pip`, `jinx`, `seraph`, `jade`, `sprawl`

## Usage examples

```
{REASON:help}
{REASON:panel-celery-vesper-rook|effort=xhigh|loop=4}
{REASON:agi-celery-jade|effort=xhigh}
{REASON:agi-rocket-heavy|effort=xhigh|loop=3}
{REASON:iheavy}
```

- `loop=1..4` → Loop4-HC latent depth (prompt space only)
- `panel-*` or `heavy` → Make-it-Heavy multi-angle debate then synthesis
- `celery` is the user persona construct — storyteller never speaks or acts for them

## Package contents

| Path | Purpose |
|------|---------|
| `chat_template.jinja` | Pointer to live HF template |
| `agents/` | Full character / world cards for Osaurus agents |
| `ASHENTALE_BIBLE.md` | Maximum-detail world + character bible |
| `LOCAL_RP_STACK.md` | Full local immersive RP stack setup (M5 / 32 GB focus) |

Point Osaurus at the HF model above. Nothing external beyond your existing MLX / oMLX / Osaurus install is required for the constructs themselves.
