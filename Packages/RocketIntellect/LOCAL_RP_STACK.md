# Full Local Immersive RP Stack Setup Guide
(M5 MacBook Pro 32 GB focus – tools & workflow only)

## Core Architecture

```
User Input
    ↓
Marinara Engine (frontend / RPG mode / memory / sprites / weather)
    ↓
Osaurus (local inference server + agents + memory)
    ↓
Specialized tools for media:
  • Graphis          → still images
  • Phosphene        → video + synchronized sound
  • yovoice / mlx-audio → speech, voice, SFX
    ↓
Optional: ComfyUI for advanced LoRA stacking / custom workflows
```

Everything stays local and offline once installed.

---

## Required Tools (with links)

| Purpose              | Tool                  | Link / Install source                          | Notes |
|----------------------|-----------------------|------------------------------------------------|-------|
| Text backend + agents | **Osaurus**          | https://osaurus.ai  or `brew install osaurus` | Native Swift, OpenAI-compatible server on port 1337 |
| Immersive frontend   | **Marinara Engine**  | https://github.com/Pasta-Devs/Marinara-Engine<br>https://spicymarinara.github.io | RPG mode, sprites, backgrounds, live weather, Game Mode |
| Still images         | **Graphis**          | https://github.com/Campfire7/graphis           | Native macOS app, fully local |
| Video + sound        | **Phosphene**        | https://phosphene.video<br>https://github.com/mrbizarro/phosphene | Text-to-video / image-to-video with sound |
| Voice / Speech / SFX | **yovoice**          | https://github.com/leemysw/yovoice             | Local voice studio |
| Audio engine         | **mlx-audio**        | `pip install mlx-audio`                        | Used by yovoice and other tools |
| Advanced image/video workflows | **ComfyUI**     | https://github.com/Comfy-Org/ComfyUI           | Optional but powerful for LoRA merging & custom pipelines |
| Extra audio studio   | **VoiceStudio**      | https://github.com/debpalash/VoiceStudio       | Optional richer voice tools |
| All-in-one media suite | **NVAI-open**      | https://github.com/Mantux775/NVAI-open         | Optional consolidated studio |

---

## Setup Order (Do this sequence)

**1. System preparation**
- Update to latest macOS (15.5+ recommended, 26+ for some advanced features).
- Install Homebrew if you don’t have it:  
  `/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"`
- Install Python 3.11+ via Homebrew or official installer.
- Free up disk space (models and caches will take tens of GB).

**2. Install Osaurus (text / agent backbone)**
```bash
brew install osaurus
# or download the .dmg from osaurus.ai
```
- Launch Osaurus.
- Go to Settings → Local Models and download at least one model (or point it at existing MLX models).
- Confirm the server is running (default: `http://127.0.0.1:1337`).
- Test with a simple curl or the built-in chat.
- Recommended model for this package:  
  `MC7ever/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3-TBv3-Loop4` (already has Rocket Intellect V3.2.1 template + Ashentale constructs).

**3. Install Marinara Engine (immersive frontend)**
```bash
git clone https://github.com/Pasta-Devs/Marinara-Engine.git
cd Marinara-Engine
# Follow the README for build / install (usually npm or cargo depending on version)
```
- Open Marinara.
- Go to Connections / Local Model settings.
- Point it at Osaurus: `http://127.0.0.1:1337/v1` (or the exact OpenAI-compatible endpoint).
- Enable RPG mode / Game Mode.
- Import or create character cards and set up memory.
- Load the Ashentale constructs via the Rocket Intellect agents in this package.

**4. Install Graphis (images)**
```bash
git clone https://github.com/Campfire7/graphis.git
# Follow build instructions (native macOS app)
# or check for pre-built releases
```
- Launch Graphis.
- Let it download the required image model on first run.
- Test a simple prompt.

**5. Install Phosphene (video)**
- Download from https://phosphene.video or clone the GitHub repo.
- Open the app.
- Allow it to download the video models on first launch.
- Test a short text-to-video or image-to-video generation.

**6. Install audio tools**
```bash
pip install mlx-audio
git clone https://github.com/leemysw/yovoice.git
cd yovoice
# Follow README (usually pip install -e . or similar)
```
- Launch yovoice.
- Configure it to use mlx-audio backends.
- Test voice generation / cloning.

**7. Optional but recommended: ComfyUI**
```bash
git clone https://github.com/Comfy-Org/ComfyUI.git
cd ComfyUI
pip install -r requirements.txt
python main.py
```
- Use this later for merging LoRAs, custom pipelines, or batch generation.

---

## Daily Workflow

1. **Start services**
   - Launch Osaurus (keep it running in the background).
   - Launch Marinara Engine and connect it to Osaurus.
   - Keep Graphis, Phosphene, and yovoice ready (or launch on demand).

2. **Roleplay session**
   - Work primarily inside Marinara Engine (RPG mode preferred).
   - Write actions / dialogue as normal.
   - When you want a visual:
     - Copy a detailed description from the RP.
     - Paste into Graphis → generate still image.
     - Or paste into Phosphene → generate short video clip with sound.
   - For character voice:
     - Send dialogue lines to yovoice / mlx-audio.
     - Play the generated audio alongside the text.

3. **Memory & continuity**
   - Use Marinara’s built-in memory + Osaurus agents to keep long-term character and world state.
   - Periodically summarize older parts of the conversation so the active context stays manageable.
   - The Rocket Intellect `{REASON:…}` tags + Ashentale constructs keep the cast consistent.

4. **Media refinement loop**
   - Generate → review → regenerate with tighter prompt.
   - Save good images/videos into a project folder.
   - Optionally feed generated images back into Phosphene for animation or into the RP as visual references.

5. **Advanced (when comfortable)**
   - Use ComfyUI to merge multiple LoRAs into single stronger adapters.
   - Build custom workflows that automatically send RP text snippets to image/video tools.
   - Use Osaurus agents to trigger media generation via tools/API calls.

---

## Memory & Performance Tips (32 GB)

- Keep only one heavy process active at a time when possible (text + one media tool).
- Close unused apps.
- Use the tools’ built-in quantization / lower-resolution options for video and images when memory is tight.
- Restart Osaurus / clear caches if KV cache grows too large during very long sessions.
- Store generated media on an external drive if internal storage fills up.

---

## Quick Start Checklist

- [ ] Homebrew installed  
- [ ] Osaurus installed and serving on port 1337  
- [ ] Marinara Engine installed and connected to Osaurus  
- [ ] Graphis installed and first model downloaded  
- [ ] Phosphene installed and first model downloaded  
- [ ] yovoice + mlx-audio working  
- [ ] Test full loop: text in Marinara → image in Graphis → short video in Phosphene → voice in yovoice  
- [ ] Rocket Intellect model + Ashentale agents loaded  

Once the above is green, you have a complete local immersive environment.

Would you like the next level of detail on any single piece (e.g. exact Marinara connection settings, Phosphene first-run options, or a sample daily session script)?
