"""Multi-scenario multi-agent reasoning, tool-call, and critic-gate simulation."""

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
    tokens_used: int = 0


@dataclass(frozen=True)
class MessageEdge:
    """Directed typed message between two agents."""

    src: str
    dst: str
    channel: str
    round_idx: int
    accepted: bool
    payload: str = ""


@dataclass(frozen=True)
class SwarmSimulation:
    """Complete simulation trace ready for SVG or Canvas rendering."""

    scenario_name: str
    agents: tuple[AgentNode, ...]
    edges: tuple[MessageEdge, ...]
    convergence_score: float
    critic_catches: int
    total_tokens: int


SCENARIOS = ("security_sandbox", "pp_race_fix", "spec_decode_gate")


def run_simulation(scenario: str = "security_sandbox") -> SwarmSimulation:
    """Run one of three multi-agent verification episodes."""
    if scenario not in SCENARIOS:
        raise ValueError(f"Unknown scenario {scenario!r}; expected one of {SCENARIOS}")

    agents = (
        AgentNode("planner", "Planner", 150, 190, "#00f0ff", 42, 410),
        AgentNode("researcher", "RAG Scout", 355, 105, "#38bdf8", 68, 820),
        AgentNode("coder", "Synthesizer", 565, 105, "#a855f7", 95, 1340),
        AgentNode("critic", "Adversarial Critic", 565, 275, "#f59e0b", 54, 690),
        AgentNode("verifier", "AST & Test Gate", 770, 190, "#10b981", 31, 280),
    )

    if scenario == "pp_race_fix":
        edges = (
            MessageEdge("planner", "researcher", "trace_pp_loop", 1, True, "Locate _executor_loop_pp pause paths"),
            MessageEdge("researcher", "coder", "v1_pause_ctx", 2, True, "Compare with _executor_loop V1 handler"),
            MessageEdge("coder", "critic", "patch_v1", 3, False, "Add _terminate_requests + _pause_requests"),
            MessageEdge("critic", "coder", "reject_inflight", 4, False, "Check microbatch in-flight guard"),
            MessageEdge("coder", "verifier", "patch_v2", 5, True, "Guard + AST regression test"),
            MessageEdge("verifier", "planner", "verified_ok", 6, True, "py_compile + pytest 1/1 passed"),
        )
        score = 0.96
    elif scenario == "spec_decode_gate":
        edges = (
            MessageEdge("planner", "researcher", "audit_draft", 1, True, "Inspect EAGLE3 grammar mask"),
            MessageEdge("researcher", "coder", "mask_contract", 2, True, "Token bitmask alignment spec"),
            MessageEdge("coder", "critic", "patch_v1", 3, False, "Apply bitmask before draft sample"),
            MessageEdge("critic", "coder", "reject_eos", 4, False, "EOS token masked on empty stop"),
            MessageEdge("coder", "verifier", "patch_v2", 5, True, "Preserve EOS + grammar mask"),
            MessageEdge("verifier", "planner", "verified_ok", 6, True, "Deterministic grammar suite passed"),
        )
        score = 0.97
    else:
        edges = (
            MessageEdge("planner", "researcher", "query_plan", 1, True, "Scope AST sandbox & eval rules"),
            MessageEdge("researcher", "coder", "grounded_ctx", 2, True, "SymPy parse_expr CWE-95 vector"),
            MessageEdge("coder", "critic", "patch_v1", 3, False, "Allowlist ast.BinOp & ast.Call"),
            MessageEdge("critic", "coder", "reject_edge_case", 4, False, "Block __subclasses__ attr chain"),
            MessageEdge("coder", "verifier", "patch_v2", 5, True, "Strict AST whitelist + unit tests"),
            MessageEdge("verifier", "planner", "verified_ok", 6, True, "All 12 adversarial payloads blocked"),
        )
        score = 0.98

    critic_catches = sum(1 for e in edges if not e.accepted)
    total_tokens = sum(a.tokens_used for a in agents)
    return SwarmSimulation(
        scenario_name=scenario,
        agents=agents,
        edges=edges,
        convergence_score=score,
        critic_catches=critic_catches,
        total_tokens=total_tokens,
    )


def run_default_simulation() -> SwarmSimulation:
    """Run the default Planner->Researcher->Coder->Critic->Verifier episode."""
    return run_simulation("security_sandbox")
