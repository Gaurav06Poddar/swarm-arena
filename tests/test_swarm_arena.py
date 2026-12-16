import xml.etree.ElementTree as ET

from swarm_arena.arena import SCENARIOS, run_default_simulation, run_simulation
from swarm_arena.svg_render import render_swarm_svg


def test_default_simulation_records_critic_catches() -> None:
    sim = run_default_simulation()
    assert len(sim.agents) == 5
    assert sim.critic_catches == 2
    assert sim.total_tokens > 0
    assert sim.convergence_score > 0.9


def test_all_scenarios_run_cleanly() -> None:
    for name in SCENARIOS:
        sim = run_simulation(name)
        assert sim.scenario_name == name
        assert len(sim.edges) == 6


def test_render_swarm_svg_is_valid_xml() -> None:
    sim = run_default_simulation()
    svg = render_swarm_svg(sim)
    root = ET.fromstring(svg)
    assert root.tag.endswith("svg")
    assert "SwarmArena" in svg
