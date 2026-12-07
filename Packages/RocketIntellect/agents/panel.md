# Agent Panel & Swarm

## Single-model panel (template-native)

Use tags already in `chat_template.jinja`:

```
{REASON:panel}
{REASON:heavy}
{REASON:panel-celery-vesper-rook|effort=xhigh|loop=3}
{REASON:agi-rocket-heavy}
{REASON:agi-vesper-rook}
```

The template expands these into multi-persona system instructions. One local model runs all roles sequentially then synthesizes.

## Multi-model swarm (Osaurus + multiple backends)

`swarm.yaml` + `rocket_swarm.py` (stdlib urllib) let you assign different constructs to different OpenAI-compatible endpoints.

Workflow:
1. User prompt → Orchestrator expands into sub-tasks
2. Each agent called with `{REASON:<tag>}` system bias
3. Orchestrator synthesizes final answer
4. Storyteller never speaks for Celery

## Recommended Ashentale panels

```
{REASON:panel-vesper-ash-seraph}
{REASON:panel-rook-vex-jinx}
{REASON:agi-celery-vesper|effort=xhigh|loop=4}
{REASON:cyberpunk+vesper+chrome}
```

## Flags

- `effort=low|medium|high|xhigh`
- `loop=1..4`
- New chat + one regen when switching heavy modes
