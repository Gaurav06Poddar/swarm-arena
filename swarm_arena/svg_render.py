"""Animated SVG renderer for SwarmArena topologies."""

from __future__ import annotations

from html import escape
from .arena import SwarmSimulation


def render_swarm_svg(sim: SwarmSimulation, width: int = 920, height: int = 380) -> str:
    """Render an animated dark-mode SVG of the multi-agent verification loop."""
    by_id = {a.agent_id: a for a in sim.agents}
    edge_elems: list[str] = []
    pulses: list[str] = []

    for idx, edge in enumerate(sim.edges):
        s = by_id[edge.src]
        d = by_id[edge.dst]
        mx = (s.x + d.x) / 2.0
        my = (s.y + d.y) / 2.0 + (-26 if idx % 2 == 0 else 26)
        pid = f"swarm_e_{idx}"
        color = "#10b981" if edge.accepted else "#f59e0b"
        dash = "" if edge.accepted else 'stroke-dasharray="5 4"'
        path_d = f"M {s.x:.1f} {s.y:.1f} Q {mx:.1f} {my:.1f} {d.x:.1f} {d.y:.1f}"
        edge_elems.append(
            f'<path id="{pid}" d="{path_d}" fill="none" stroke="{color}" '
            f'stroke-width="2.0" stroke-opacity="0.72" {dash}/>'
        )
        edge_elems.append(
            f'<text x="{mx:.1f}" y="{my - 6:.1f}" text-anchor="middle" fill="{color}" '
            f'font-family="ui-monospace,SFMono-Regular,Menlo,monospace" font-size="10">{escape(edge.channel)}</text>'
        )
        pulses.append(
            f'<circle r="3.4" fill="{color}" filter="url(#sglow)">'
            f'<animateMotion dur="2.6s" repeatCount="indefinite" begin="{idx * 0.42:.2f}s">'
            f'<mpath href="#{pid}"/>'
            f"</animateMotion></circle>"
        )

    node_elems: list[str] = []
    for a in sim.agents:
        node_elems.append(
            f'<g transform="translate({a.x:.1f},{a.y:.1f})">'
            f'<rect x="-66" y="-26" width="132" height="52" rx="11" fill="#0b1326" stroke="{a.accent}" stroke-width="1.6"/>'
            f'<text x="0" y="-4" text-anchor="middle" fill="#f8fafc" font-family="system-ui,-apple-system,Segoe UI,sans-serif" font-size="12" font-weight="700">{escape(a.role)}</text>'
            f'<text x="0" y="14" text-anchor="middle" fill="#94a3b8" font-family="ui-monospace,SFMono-Regular,Menlo,monospace" font-size="10">{a.latency_ms} ms</text>'
            f"</g>"
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="SwarmArena Multi-Agent Verification Topology">
  <defs>
    <linearGradient id="sbg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#050811"/>
      <stop offset="100%" stop-color="#0d1428"/>
    </linearGradient>
    <filter id="sglow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="2.5" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <rect width="{width}" height="{height}" rx="14" fill="url(#sbg)" stroke="#1e293b" stroke-width="1.5"/>
  <text x="26" y="34" fill="#f8fafc" font-family="system-ui,-apple-system,Segoe UI,sans-serif" font-size="16" font-weight="700">SwarmArena • Adversarial Multi-Agent Verification Mesh</text>
  <text x="26" y="53" fill="#94a3b8" font-family="ui-monospace,SFMono-Regular,Menlo,monospace" font-size="11">agents={len(sim.agents)} • critic_catches={sim.critic_catches} • convergence={sim.convergence_score:.2f}</text>
  <circle cx="{width - 34}" cy="34" r="5" fill="#00f0ff">
    <animate attributeName="opacity" values="1;0.3;1" dur="1.6s" repeatCount="indefinite"/>
  </circle>
  <text x="{width - 46}" y="38" text-anchor="end" fill="#67e8f9" font-family="ui-monospace,SFMono-Regular,Menlo,monospace" font-size="11">ARENA LIVE</text>
  {"".join(edge_elems)}
  {"".join(pulses)}
  {"".join(node_elems)}
  <text x="26" y="{height - 18}" fill="#64748b" font-family="ui-monospace,SFMono-Regular,Menlo,monospace" font-size="10">Green solid: verified handoff  |  Amber dashed: critic-caught hallucination / retry loop</text>
</svg>
'''
