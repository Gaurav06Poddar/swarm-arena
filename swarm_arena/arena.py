"""Deterministic multi-agent reasoning, tool-call, and critic-gate simulation."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AgentNode:
    """One specialized agent in the SwarmArena graph."""

    agent_id: str
    role: str
    x: float
    y: float
    accent: str
    latency_ms: int


@dataclass(frozen=True)
class MessageEdge:
    """Directed typed message between two agents."""

    src: str
    dst: str
    channel: str
    round_idx: int
    accepted: bool


@dataclass(frozen=True)
class SwarmSimulation:
    """Complete simulation trace ready for SVG or Canvas rendering."""

    agents: tuple[AgentNode, ...]
    edges: tuple[MessageEdge, ...]
    convergence_score: float
    critic_catches: int


def run_default_simulation() -> SwarmSimulation:
    """Run a 5-agent Planner->Researcher->Coder->Critic->Verifier episode."""
    agents = (
        AgentNode("planner", "Planner", 150, 190, "#00f0ff", 42),
        AgentNode("researcher", "RAG Scout", 355, 105, "#38bdf8", 68),
        AgentNode("coder", "Synthesizer", 565, 105, "#a855f7", 95),
        AgentNode("critic", "Adversarial Critic", 565, 275, "#f59e0b", 54),
        AgentNode("verifier", "AST & Test Gate", 770, 190, "#10b981", 31),
    )
    edges = (
        MessageEdge("planner", "researcher", "query_plan", 1, True),
        MessageEdge("researcher", "coder", "grounded_ctx", 2, True),
        MessageEdge("coder", "critic", "patch_v1", 3, False),
        MessageEdge("critic", "coder", "reject_edge_case", 4, False),
        MessageEdge("coder", "verifier", "patch_v2", 5, True),
        MessageEdge("verifier", "planner", "verified_ok", 6, True),
    )
    critic_catches = sum(1 for e in edges if not e.accepted)
    return SwarmSimulation(
        agents=agents,
        edges=edges,
        convergence_score=0.98,
        critic_catches=critic_catches,
    )
