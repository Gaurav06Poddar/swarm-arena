"""CLI for SwarmArena SVG generation."""

from __future__ import annotations

import argparse
from pathlib import Path

from .arena import run_default_simulation
from .svg_render import render_swarm_svg


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Render SwarmArena animated SVG.")
    parser.add_argument("--out", type=Path, default=Path("assets/swarm-arena-live.svg"))
    args = parser.parse_args(argv)

    sim = run_default_simulation()
    svg = render_swarm_svg(sim)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(svg, encoding="utf-8")
    print(f"Wrote {args.out} ({len(svg)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
