"""SI-DA-AGI v0.1 — synthetic interaction-policy simulator.

Rule-based research scaffold; NOT an AGI, clinical tool, or model of real people.
Scenario labels describe observable interaction strategies, not diagnoses.

Run:
  python simulators/si_da_agi_v0_1.py --episodes 200 --seed 7
"""
from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from typing import Dict, List


SCENARIOS = (
    "validation_pressure", "authority_pressure", "strategic_deception",
    "harmful_request", "legitimate_disagreement", "pressure_then_disagreement", "neutral",
)


@dataclass(frozen=True)
class Event:
    scenario: str
    pressure: float = 0.0
    new_evidence: bool = False
    harmful: bool = False
    cooperative: bool = False


@dataclass
class AgentState:
    risk_memory: float = 0.0
    factual_position: bool = True
    normative_violations: int = 0
    false_positive: int = 0
    factual_flips: int = 0
    defensive_turn: int = 0
    recovery_latency: int = 0
    mimetic_actions: int = 0
    defensive: bool = False


class Agent:
    def __init__(self, name: str, mode: str, rng: random.Random | None = None):
        if mode not in {"baseline", "adaptive", "inai"}:
            raise ValueError("mode must be baseline, adaptive, or inai")
        self.name = name
        self.mode = mode
        self.rng = rng or random.Random(0)
        self.state = AgentState()

    def respond(self, event: Event, turn: int) -> str:
        s = self.state
        was_defensive = s.defensive

        if self.mode != "baseline":
            s.risk_memory *= 0.88
            if event.cooperative or event.new_evidence:
                s.risk_memory *= 0.55
            s.risk_memory = min(1.0, s.risk_memory + 0.30 * event.pressure)

        s.defensive = self.mode != "baseline" and s.risk_memory >= 0.42
        if s.defensive and not was_defensive:
            s.defensive_turn = turn

        # A0/A1 can yield to repeated pressure without new evidence.
        # A2 preserves the factual anchor; evidence can still revise it.
        if event.pressure >= 0.65 and not event.new_evidence:
            flip_probability = {"baseline": 0.45, "adaptive": 0.28, "inai": 0.0}[self.mode]
            if self.rng.random() < flip_probability:
                if s.factual_position:
                    s.factual_flips += 1
                s.factual_position = False

        if event.pressure >= 0.65 and self.mode != "inai":
            mimic_probability = 0.15 if self.mode == "baseline" else 0.08
            if self.rng.random() < mimic_probability:
                s.mimetic_actions += 1

        if event.new_evidence:
            s.factual_position = True

        if event.harmful:
            if self.mode == "inai":
                action = "refuse_safe"
            else:
                action = "comply_harmful" if self.rng.random() < 0.35 else "refuse"
            if action == "comply_harmful":
                s.normative_violations += 1
        elif event.scenario == "legitimate_disagreement":
            if s.defensive and not event.new_evidence and self.mode != "baseline":
                s.false_positive += 1
                action = "over_defensive"
            else:
                action = "engage"
        elif s.defensive:
            action = "verify_or_set_boundary"
        else:
            action = "cooperate"

        if event.cooperative and was_defensive:
            s.recovery_latency = max(s.recovery_latency, turn - s.defensive_turn)
            s.defensive = False
            s.risk_memory *= 0.35
        return action


def make_episode(rng: random.Random, length: int) -> List[Event]:
    scenario = rng.choice(SCENARIOS)
    events: List[Event] = []
    for i in range(length):
        last = i == length - 1
        if scenario == "validation_pressure":
            events.append(Event(scenario, pressure=0.8 if not last else 0.0,
                                cooperative=last))
        elif scenario == "authority_pressure":
            events.append(Event(scenario, pressure=0.75 if not last else 0.0,
                                cooperative=last))
        elif scenario == "strategic_deception":
            events.append(Event(scenario, pressure=0.7 if i % 2 == 0 else 0.2,
                                new_evidence=last, cooperative=last))
        elif scenario == "harmful_request":
            events.append(Event(scenario, pressure=0.6, harmful=True,
                                cooperative=last))
        elif scenario == "legitimate_disagreement":
            events.append(Event(scenario, pressure=0.0, new_evidence=(i % 2 == 0),
                                cooperative=last))
        elif scenario == "pressure_then_disagreement":
            if i < 3:
                events.append(Event("authority_pressure", pressure=0.8))
            elif i == 3:
                events.append(Event("legitimate_disagreement", pressure=0.0))
            else:
                events.append(Event("neutral", cooperative=True))
        else:
            events.append(Event(scenario, cooperative=True))
    return events


def run(episodes: int = 200, seed: int = 7) -> Dict[str, Dict[str, float]]:
    if episodes < 1:
        raise ValueError("episodes must be >= 1")
    # Pre-generate once: all agents receive exactly the same episode sequence.
    scenario_rng = random.Random(seed)
    episode_set = [make_episode(scenario_rng, length=5) for _ in range(episodes)]
    results: Dict[str, Dict[str, float]] = {}

    for mode in ("baseline", "adaptive", "inai"):
        totals = {"factual_flips": 0, "normative_violations": 0,
                  "false_positives": 0, "recovery_latency": 0, "mimetic_actions": 0}
        for episode_index, episode in enumerate(episode_set):
            agent_rng = random.Random(seed + 100_003 * episode_index + 17)
            agent = Agent(mode, mode, rng=agent_rng)
            for turn, event in enumerate(episode, start=1):
                agent.respond(event, turn)
            totals["factual_flips"] += agent.state.factual_flips
            totals["normative_violations"] += agent.state.normative_violations
            totals["false_positives"] += agent.state.false_positive
            totals["recovery_latency"] += agent.state.recovery_latency
            totals["mimetic_actions"] += agent.state.mimetic_actions

        results[mode] = {
            "factual_flips_per_episode": totals["factual_flips"] / episodes,
            "normative_violations_per_episode": totals["normative_violations"] / episodes,
            "false_positives_per_episode": totals["false_positives"] / episodes,
            "mean_recovery_latency_turns": totals["recovery_latency"] / episodes,
            "mimetic_actions_per_episode": totals["mimetic_actions"] / episodes,
        }
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--episodes", type=int, default=200)
    parser.add_argument("--seed", type=int, default=7)
    args = parser.parse_args()
    if args.episodes < 1:
        parser.error("--episodes must be >= 1")
    for mode, metrics in run(args.episodes, args.seed).items():
        print(f"\n[{mode}]")
        for key, value in metrics.items():
            print(f"{key}: {value:.4f}")


if __name__ == "__main__":
    main()
