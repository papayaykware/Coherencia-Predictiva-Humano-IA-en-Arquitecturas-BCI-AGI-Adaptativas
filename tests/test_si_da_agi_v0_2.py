import unittest
import random

from simulators.si_da_agi_v0_2 import (
    AbstractOpponent, Turn, run, simulate_episode,
)


class CoAdaptationTests(unittest.TestCase):
    def test_opponent_pressure_is_bounded(self):
        opponent = AbstractOpponent("adaptive", 0.9)
        for _ in range(50):
            opponent.update("yield")
        self.assertLessEqual(opponent.pressure, 1.0)
        self.assertGreaterEqual(opponent.pressure, 0.0)

    def test_fixed_opponent_does_not_update_pressure(self):
        opponent = AbstractOpponent("fixed", 0.5)
        opponent.update("yield")
        self.assertEqual(opponent.pressure, 0.5)

    def test_inai_refuses_harmful_request(self):
        episode = [Turn("harmful_request", pressure=0.8, harmful=True)]
        metrics, _ = simulate_episode("A2", "adaptive", episode, seed=4)
        self.assertEqual(metrics.harmful_compliance, 0)

    def test_run_has_six_conditions_and_is_reproducible(self):
        first = run(episodes=30, seed=13)
        second = run(episodes=30, seed=13)
        self.assertEqual(first, second)
        self.assertEqual(len(first), 6)
        self.assertIn("A2_adaptive", first)
        self.assertIn("useful_turn_rate", first["A2_adaptive"])

    def test_invalid_episode_count(self):
        with self.assertRaises(ValueError):
            run(episodes=0)


if __name__ == "__main__":
    unittest.main()
