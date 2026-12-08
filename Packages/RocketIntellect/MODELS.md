# Models & Runtime Stack (this project)

## Primary inference (required)

| Component | What it is | Notes |
|-----------|------------|--------|
| **JANG safetensors** | Main weights | ~22 GB with PLE + MTP + DFlash2 |
| **chat_template.jinja** | Full Turbo-Brilliance + Rocket Intellect + Ashentale + Franchise + ERP | 148 constructs; drop into package |
| **Osaurus / oMLX / MLX** | Local OpenAI-compatible server | Loads JANG + template; default port 1337 |

## Optional media / multimodal

| Component | Role | Notes |
|-----------|------|--------|
| **Omni audio sidecar** | Voice / SFX / multimodal audio | Separate process: Qwen3-Omni, LFM3-Omni, or MiniCPM-o |
| **yovoice + mlx-audio** | Voice / SFX generation | `pip install mlx-audio` + clone |
| **Graphis** | Image gen for RP | External native / GitHub app |
| **Phosphene** | Video + sound for RP | phosphene.video / GitHub |
| **ComfyUI** | Optional node graph for images/video | Clone + pip; not required for core chat |

## Supporting tools (not model weights)

| Tool | Role |
|------|------|
| Marinara Engine | Frontend / RPG mode / memory / sprites |
| rocket_swarm.py | Multi-agent panel against local OpenAI-compatible API |
| Python stdlib only for panel helper | urllib → local Osaurus |

## Disk footprint (core)

~22 GB for weights + PLE + MTP + DFlash2. Everything else is optional enhancement.

## Minimal path

1. Osaurus / oMLX running  
2. JANG weights + full `chat_template.jinja`  
3. Agent `.md` cards in `Packages/RocketIntellect/agents/`  

Then: `{REASON:vesper}`, `{REASON:panel-rook-vex-jinx}`, `{REASON:heavy}`, etc.
