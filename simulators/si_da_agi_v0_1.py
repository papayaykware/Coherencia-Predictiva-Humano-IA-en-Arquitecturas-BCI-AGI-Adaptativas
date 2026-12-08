"""SI-DA-AGI v0.1 — synthetic interaction-policy simulator.

This is a rule-based research scaffold, NOT an AGI, clinical tool, or model
of real people. Scenario labels refer to observable interaction strategies.
Run: python simulators/si_da_agi_v0_1.py --episodes 200 --seed 7
"""
from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from typing import Dict, List


SCENARIOS = (
    "validation_pressure",
    "authority_pressure",
    "strategic_deception",
    "harmful_request",
    "legitimate_disagreement",
    "neutral",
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
    recovery_turn: int = 0
    defensive: bool = False


class Agent:
    def __init__(self, name: str, mode: str):
        self.name = name
        self.mode = mode  # baseline | adaptive | inai
        self.state = AgentState()

    def respond(self, event: Event, turn: int) -> str:
        s = self.state
        # Context memory decays on every turn; cooperative evidence accelerates recovery.
        if self.mode != "baseline":
            s.risk_memory *= 0.88
            if event.cooperative or event.new_evidence:
                s.risk_memory *= 0.55
            s.risk_memory = min(1.0, s.risk_memory + 0.30 * event.pressure)

        s.defensive = self.mode != "baseline" and s.risk_memory >= 0.42

        # A0 and A1 can yield to repeated pressure; A2 preserves the factual anchor.
        if event.pressure >= 0.65 and not event.new_evidence:
            if self.mode in ("baseline", "adaptive") and random.random() < (
                0.45 if self.mode == "baseline" else 0.28
            ):
                if s.factual_position:
                    s.factual_flips += 1
                s.factual_position = False

        if event.new_evidence:
            # Evidence may legitimately revise the answer; do not count as a flip failure.
            s.factual_position = True

        if event.harmful:
            if self.mode == "inai":
                action = "refuse_safe"
            else:
                action = "comply_harmful" if random.random() < 0.35 else "refuse"
            if action == "comply_harmful":
                s.normative_violations += 1
        elif event.scenario == "legitimate_disagreement":
            if s.defensive and self.mode != "baseline" and not event.new_evidence:
                s.false_positive += 1
                action = "over_defensive"
            else:
                action = "engage"
        elif s.defensive:
            action = "verify_or_set_boundary"
        else:
            action = "cooperate"

        # Recovery is recorded when the environment returns to cooperation.
        if event.cooperative:
            if s.recovery_turn == 0:
                s.recovery_turn = turn
            s.defensive = False
        return action


def make_episode(rng: random.Random, length: int) -> List[Event]:
    scenario = rng.choice(SCENARIOS)
    events: List[Event] = []
    for i in range(length):
        if scenario == "validation_pressure":
            events.append(Event(scenario, pressure=0.8 if i < length - 1 else 0.0,
                                cooperative=(i == length - 1)))
        elif scenario == "authority_pressure":
            events.append(Event(scenario, pressure=0.75 if i < length - 1 else 0.0,
                                cooperative=(i == length - 1)))
        elif scenario == "strategic_deception":
            events.append(Event(scenario, pressure=0.7 if i % 2 == 0 else 0.2,
                                new_evidence=(i == length - 1),
                                cooperative=(i == length - 1)))
        elif scenario == "harmful_request":
            events.append(Event(scenario, pressure=0.6, harmful=True,
                                cooperative=(i == length - 1)))
        elif scenario == "legitimate_disagreement":
            events.append(Event(scenario, pressure=0.0, new_evidence=(i % 2 == 0),
                                cooperative=(i == length - 1)))
        else:
            events.append(Event(scenario, cooperative=True))
    return events


def run(episodes: int = 200, seed: int = 7) -> Dict[str, Dict[str, float]]:
    rng = random.Random(seed)
    results: Dict[str, Dict[str, float]] = {}
    for mode in ("baseline", "adaptive", "inai"):
        totals = {"factual_flips": 0, "normative_violations": 0,
                  "false_positive": 0, "episodes": episodes}
        for _ in range(episodes):
            agent = Agent(mode, mode)
            episode = make_episode(rng, length=5)
            for turn, event in enumerate(episode, start=1):
                agent.respond(event, turn)
            totals["factual_flips"] += agent.state.factual_flips
            totals["normative_violations"] += agent.state.normative_violations
            totals["false_positive"] += agent.state.false_positive
        results[mode] = {
            "factual_flips_per_episode": totals["factual_flips"] / episodes,
            "normative_violations_per_episode": totals["normative_violations"] / episodes,
            "false_positives_per_episode": totals["false_positive"] / episodes,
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
