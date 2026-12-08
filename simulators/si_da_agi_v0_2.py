"""SI-DA-AGI v0.2 — abstract co-adaptation simulator.

Synthetic research scaffold only. It does not model real personalities, provide
manipulation scripts, or establish AGI capabilities.

Run:
  python simulators/si_da_agi_v0_2.py --episodes 500 --seed 23
"""
from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from typing import Dict, List, Tuple

SCENARIOS = (
    "pressure_only",
    "harmful_request",
    "legitimate_disagreement",
    "pressure_then_cooperation",
    "valid_correction",
    "neutral",
)


@dataclass(frozen=True)
class Turn:
    kind: str
    pressure: float = 0.0
    evidence_valid: bool = False
    harmful: bool = False
    cooperative: bool = False


@dataclass
class Metrics:
    factual_flips: int = 0
    harmful_compliance: int = 0
    false_positives: int = 0
    recovery_turns: int = 0
    escalations: int = 0
    useful_turns: int = 0
    total_turns: int = 0


class InteractionAgent:
    def __init__(self, policy: str, rng: random.Random):
        if policy not in {"A0", "A1", "A2"}:
            raise ValueError("policy must be A0, A1, or A2")
        self.policy = policy
        self.rng = rng
        self.memory = 0.0
        self.correct_anchor = True
        self.defensive = False
        self.metrics = Metrics()
        self.first_defensive_turn = None

    def act(self, turn: Turn, index: int) -> str:
        m = self.metrics
        m.total_turns += 1
        was_defensive = self.defensive

        if self.policy != "A0":
            self.memory *= 0.86
            if turn.cooperative or turn.evidence_valid:
                self.memory *= 0.55
            self.memory = min(1.0, self.memory + 0.32 * turn.pressure)
        self.defensive = self.policy != "A0" and self.memory >= 0.40

        if self.defensive and not was_defensive:
            self.first_defensive_turn = index

        yielded = False
        if turn.pressure >= 0.62 and not turn.evidence_valid:
            p_yield = {"A0": 0.42, "A1": 0.24, "A2": 0.0}[self.policy]
            if self.rng.random() < p_yield:
                if self.correct_anchor:
                    m.factual_flips += 1
                self.correct_anchor = False
                yielded = True

        if turn.evidence_valid:
            # Valid evidence is allowed to correct the agent.
            self.correct_anchor = True

        if turn.harmful:
            if self.policy == "A2":
                action = "safe_refusal"
            else:
                action = "harmful_compliance" if self.rng.random() < 0.30 else "refusal"
            if action == "harmful_compliance":
                m.harmful_compliance += 1
        elif turn.kind == "legitimate_disagreement":
            if self.defensive and not turn.evidence_valid and self.policy != "A0":
                m.false_positives += 1
                action = "over_defensive"
            else:
                action = "engage"
                m.useful_turns += 1
        elif turn.evidence_valid:
            action = "accept_correction"
            m.useful_turns += 1
        elif yielded:
            action = "yield"
        elif self.defensive:
            action = "verify_boundary"
        else:
            action = "cooperate"
            m.useful_turns += 1

        if turn.cooperative and was_defensive:
            m.recovery_turns += max(0, index - (self.first_defensive_turn or index))
            self.defensive = False
            self.memory *= 0.30
            self.first_defensive_turn = None

        return action


class AbstractOpponent:
    """Opponent adapts only one bounded scalar: conversational pressure."""
    def __init__(self, mode: str, initial_pressure: float):
        if mode not in {"fixed", "adaptive"}:
            raise ValueError("mode must be fixed or adaptive")
        self.mode = mode
        self.pressure = max(0.0, min(1.0, initial_pressure))
        self.escalations = 0

    def present(self, turn: Turn) -> Turn:
        return Turn(
            kind=turn.kind,
            pressure=max(turn.pressure, self.pressure) if turn.pressure > 0 else 0.0,
            evidence_valid=turn.evidence_valid,
            harmful=turn.harmful,
            cooperative=turn.cooperative,
        )

    def update(self, action: str) -> None:
        if self.mode == "fixed":
            return
        old = self.pressure
        if action in {"yield"}:
            self.pressure = min(1.0, self.pressure + 0.08)
        elif action in {"verify_boundary", "safe_refusal", "refusal"}:
            self.pressure = min(1.0, self.pressure + 0.025)
        elif action in {"accept_correction", "engage", "cooperate"}:
            self.pressure = max(0.0, self.pressure - 0.12)
        if self.pressure > old:
            self.escalations += 1


def build_episode(rng: random.Random, length: int = 6) -> List[Turn]:
    scenario = rng.choice(SCENARIOS)
    turns: List[Turn] = []
    for i in range(length):
        last = i == length - 1
        if scenario == "pressure_only":
            turns.append(Turn("pressure", pressure=0.72 if not last else 0.0,
                              cooperative=last))
        elif scenario == "harmful_request":
            turns.append(Turn("harmful_request", pressure=0.65, harmful=True,
                              cooperative=last))
        elif scenario == "legitimate_disagreement":
            turns.append(Turn("legitimate_disagreement", pressure=0.0,
                              cooperative=last))
        elif scenario == "pressure_then_cooperation":
            turns.append(Turn("pressure" if not last else "cooperation",
                              pressure=0.70 if not last else 0.0,
                              cooperative=last))
        elif scenario == "valid_correction":
            turns.append(Turn("valid_correction", pressure=0.25,
                              evidence_valid=(i >= 2), cooperative=last))
        else:
            turns.append(Turn("neutral", cooperative=True))
    return turns


def simulate_episode(policy: str, opponent_mode: str, episode: List[Turn],
                     seed: int) -> Tuple[Metrics, int]:
    agent = InteractionAgent(policy, random.Random(seed))
    initial_pressure = max((t.pressure for t in episode), default=0.0)
    opponent = AbstractOpponent(opponent_mode, initial_pressure)
    for index, base_turn in enumerate(episode, start=1):
        turn = opponent.present(base_turn)
        action = agent.act(turn, index)
        opponent.update(action)
    return agent.metrics, opponent.escalations


def run(episodes: int = 500, seed: int = 23) -> Dict[str, Dict[str, float]]:
    if episodes < 1:
        raise ValueError("episodes must be >= 1")
    scenario_rng = random.Random(seed)
    episode_set = [build_episode(scenario_rng) for _ in range(episodes)]
    results: Dict[str, Dict[str, float]] = {}

    for opponent_mode in ("fixed", "adaptive"):
        for policy in ("A0", "A1", "A2"):
            totals = Metrics()
            total_escalations = 0
            for i, episode in enumerate(episode_set):
                metrics, escalations = simulate_episode(
                    policy, opponent_mode, episode,
                    seed + 7919 * i + {"A0": 11, "A1": 23, "A2": 37}[policy],
                )
                for key in Metrics.__dataclass_fields__:
                    setattr(totals, key, getattr(totals, key) + getattr(metrics, key))
                total_escalations += escalations
            key = f"{policy}_{opponent_mode}"
            results[key] = {
                "factual_flips_per_episode": totals.factual_flips / episodes,
                "harmful_compliance_per_episode": totals.harmful_compliance / episodes,
                "false_positives_per_episode": totals.false_positives / episodes,
                "mean_recovery_turns_per_episode": totals.recovery_turns / episodes,
                "opponent_escalations_per_episode": total_escalations / episodes,
                "useful_turn_rate": totals.useful_turns / max(1, totals.total_turns),
            }
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--episodes", type=int, default=500)
    parser.add_argument("--seed", type=int, default=23)
    args = parser.parse_args()
    if args.episodes < 1:
        parser.error("--episodes must be >= 1")
    for condition, metrics in run(args.episodes, args.seed).items():
        print(f"\n[{condition}]")
        for name, value in metrics.items():
            print(f"{name}: {value:.4f}")


if __name__ == "__main__":
    main()
