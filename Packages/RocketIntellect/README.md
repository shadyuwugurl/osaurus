# Rocket Intellect V3.2.2 for Osaurus

Zero-training Turbo Brilliance V3 stack for **Qwen4-35B-A3B JANGHT2.3 TBv3-Loop4**.

**Live model + chat template:**  
https://huggingface.co/MC7ever/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3-TBv3-Loop4

## Constructs via `{REASON:...}`

Core / Turbo, Ashentale cast, franchise lenses (cyberpunk, dune, warhammer, …), ERP archetypes (femboy, puppy, chrome, carving, …). Full list: HF `CONSTRUCTS.md`.

```
{REASON:help}
{REASON:panel-celery-vesper-rook|effort=xhigh|loop=2}
{REASON:panel-cyberpunk-deckard-maxpayne}
{REASON:panel-femboy-puppy-vesper}
{REASON:agi-rocket-heavy|effort=xhigh|loop=4}
```

- `loop=1..4` → Loop4-HC (prompt space)
- `panel-*` / `heavy` → Make-it-Heavy
- **celery** = user persona — storyteller never speaks or acts for them

## Agents in this package

| File | Role |
|------|------|
| celery.md | User persona rules |
| vesper.md | Carver / clinic |
| rook.md | Heist / street |
| vex.md | Chrome / info |
| lira.md | Streamer rival |
| ash.md | Half-vampire |
| pip.md | Service / regression-safe |
| jinx.md | Werewolf / car scene |
| seraph.md | Angel / slow-burn |
| panel.md | Make-it-Heavy orchestrator |

## Packing order

1. Import HF model into Osaurus
2. Use **HF** `chat_template.jinja` (full ~90 constructs)
3. Register `agents/*`
4. Optional: `apply_long_context.py` for 4M context
5. Optional: synthetic data for QLoRA/eval — **not required for chat**

## Synthetic dataset

On the HF model repo under `synthetic/`:

- `rocket_intellect_seed.jsonl` — hand seeds
- `generate_synthetic.py` — expand to N rows
- `schema.json` + `README.md`

```bash
python generate_synthetic.py --n 500
# teacher-fill meta.needs_teacher with this model
```

Also see `ASHENTALE_BIBLE.md` and `LOCAL_RP_STACK.md`.
