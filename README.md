# SwarmArena

**Adversarial Multi-Agent Verification & Tool-Use Simulation Arena**

[Launch Live Interactive Arena](https://gaurav06poddar.github.io/swarm-arena/)

<div align="center">
  <img src="./assets/swarm-arena-live.svg" alt="SwarmArena Animated Multi-Agent Verification Mesh" width="100%" />
</div>

## Highlights

- **Typed Multi-Agent Simulation** (`swarm_arena/arena.py`): Models Planner, RAG Scout, Synthesizer, Adversarial Critic, and AST & Test Gate agents with round-by-round handoffs and critic-catch tracking.
- **Animated SVG Export** (`swarm_arena/svg_render.py`): Renders zero-JS dark-mode topology SVGs with pulsing `<animateMotion>` message packets.
- **Interactive Canvas Arena** (`docs/index.html`): Watch live handoffs, step through rounds manually, and observe critic rejections vs. verified merges.

## Quickstart

```bash
python3 -m swarm_arena.cli --out assets/swarm-arena-live.svg
pytest -v
```
