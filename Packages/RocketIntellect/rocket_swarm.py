#!/usr/bin/env python3
"""Rocket Intellect multi-agent swarm — stdlib only.
Talks to one or more OpenAI-compatible local servers (Osaurus / oMLX / llama.cpp).
"""
from __future__ import annotations
import json, os, sys, urllib.request, urllib.error

DEFAULT_BASE = os.environ.get("OSAURUS_BASE", "http://127.0.0.1:1337/v1")
DEFAULT_MODEL = os.environ.get("OSAURUS_MODEL", "local")

def chat(messages, *, base=DEFAULT_BASE, model=DEFAULT_MODEL, temperature=0.7, max_tokens=2048):
    payload = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "stream": False,
    }
    req = urllib.request.Request(
        base.rstrip("/") + "/chat/completions",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=600) as resp:
        data = json.loads(resp.read().decode())
    return data["choices"][0]["message"]["content"]

ROSTER = {
    "orchestrator": "rocket",
    "builder": "coder",
    "skeptic": "house",
    "empiricist": "curie",
    "strategist": "stark",
    "storyteller": "story",
}

def run_panel(user_prompt, agents=None, *, effort="high", base=DEFAULT_BASE, model=DEFAULT_MODEL):
    agents = agents or list(ROSTER.values())
    takes = []
    for tag in agents:
        sys_msg = f"You are the {{REASON:{tag}}} construct. Stay in role. Do not speak for the user persona Celery."
        user = f"{{REASON:{tag}|effort={effort}}} {user_prompt}"
        out = chat(
            [{"role": "system", "content": sys_msg},
             {"role": "user", "content": user}],
            base=base, model=model,
        )
        takes.append(f"### {tag}\n{out}")
    synth_prompt = (
        "Synthesize the following independent agent takes into one final answer. "
        "Resolve conflicts, keep high signal, zero fluff. Label residual disagreements.\n\n"
        + "\n\n".join(takes)
    )
    final = chat(
        [{"role": "system", "content": "You are the Rocket/Heavy synthesizer."},
         {"role": "user", "content": f"{{REASON:heavy|effort={effort}}} {synth_prompt}"}],
        base=base, model=model,
    )
    return final

def main(argv):
    if len(argv) < 2:
        print("Usage: rocket_swarm.py 'your prompt' [agent1,agent2,...]")
        print("Env: OSAURUS_BASE OSAURUS_MODEL")
        return 2
    prompt = argv[1]
    agents = argv[2].split(",") if len(argv) > 2 else None
    try:
        print(run_panel(prompt, agents))
    except urllib.error.URLError as e:
        print(f"Server unreachable at {DEFAULT_BASE}: {e}", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
